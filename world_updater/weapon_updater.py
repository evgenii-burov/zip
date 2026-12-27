import math
import pygame

from config import (
    ENEMY_AIM_TURN_RATE,
    ENEMY_AIM_UPDATE_INTERVAL,
    ENEMY_FIRE_CD,
    ENEMY_LASER_AIM_DURATION,
    ENEMY_LASER_COOLDOWN,
    ENEMY_LASER_FIRE_DURATION,
    ENEMY_LASER_MAX_LEAD_TIME,
    ENEMY_LASER_WARNING_DURATION,
    ENEMY_LASER_WIDTH,
    MAX_LEAD_TIME,
    PLAYER_FIRE_CD,
    PROJECTILE_ENEMY_COLOR,
    PROJECTILE_ENEMY_RADIUS,
    PROJECTILE_ENEMY_VELOCITY,
    PROJECTILE_FRIENDLY_COLOR,
    PROJECTILE_FRIENDLY_RADIUS,
    PROJECTILE_FRIENDLY_VELOCITY,
)
from entities.enemy import random_attack_delay
from entities.projectile import Projectile
from entities.hitscan_enemy import HitscanEnemy
from entities.projectile_enemy import ProjectileEnemy
from .funcs import (
    damage_player,
    intercept_time,
    line_intersects_walls,
    normalize,
    ray_endpoint,
    segment_intersects_circle,
)


def update_weapons(world, keys, dt):
    update_player_weapon(world, keys, dt)
    update_enemy_weapons(world, dt)


def update_player_weapon(world, keys, dt):
    player = world.player
    if not player.active:
        return

    player.fire_cd = max(player.fire_cd - dt, 0)
    if player.fire_cd > 0:
        return

    direction = (
        int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT]),
        int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP]),
    )
    if direction == (0, 0):
        return

    dx, dy = normalize(*direction)
    world.friendly_projectiles.append(Projectile(
        pos0=player.position,
        radius=PROJECTILE_FRIENDLY_RADIUS,
        velocity=(dx * PROJECTILE_FRIENDLY_VELOCITY,
                  dy * PROJECTILE_FRIENDLY_VELOCITY),
        color=PROJECTILE_FRIENDLY_COLOR,
    ))
    player.fire_cd = PLAYER_FIRE_CD


def update_enemy_weapons(world, dt):
    for enemy in world.enemies:
        if not enemy.active:
            continue
        if isinstance(enemy, HitscanEnemy):
            update_enemy_laser(enemy, world, dt)
        elif isinstance(enemy, ProjectileEnemy):
            update_enemy_projectile_weapon(enemy, world, dt)


def update_enemy_projectile_weapon(enemy, world, dt):
    update_enemy_aim(enemy, world.player, dt)
    enemy.fire_cd = max(enemy.fire_cd - dt, 0)
    if enemy.fire_cd > 0:
        return
    if line_intersects_walls(enemy.position, world.player.position, world.map.walls):
        return

    world.enemy_projectiles.append(Projectile(
        pos0=enemy.position,
        radius=PROJECTILE_ENEMY_RADIUS,
        velocity=(enemy.aim_direction[0] * PROJECTILE_ENEMY_VELOCITY,
                  enemy.aim_direction[1] * PROJECTILE_ENEMY_VELOCITY),
        color=PROJECTILE_ENEMY_COLOR,
    ))
    enemy.fire_cd = random_attack_delay(ENEMY_FIRE_CD)


def update_enemy_laser(enemy, world, dt):
    player = world.player
    if enemy.laser_phase in ("cooldown", "aiming"):
        update_enemy_aim(enemy, player, dt)
        enemy.laser_direction = enemy.aim_direction
        enemy.laser_target_position = enemy.aim_target_position

    if enemy.laser_phase == "cooldown":
        enemy.laser_phase_timer -= dt
        if enemy.laser_phase_timer <= 0:
            enemy.laser_phase = "aiming"
            enemy.laser_phase_timer = ENEMY_LASER_AIM_DURATION
        return

    if enemy.laser_phase == "aiming":
        enemy.laser_phase_timer -= dt
        if enemy.laser_phase_timer <= 0:
            enemy.laser_phase = "warning"
            enemy.laser_phase_timer = ENEMY_LASER_WARNING_DURATION
        return

    if enemy.laser_phase == "warning":
        enemy.laser_phase_timer -= dt
        if enemy.laser_phase_timer <= 0:
            enemy.laser_phase = "firing"
            enemy.laser_phase_timer = ENEMY_LASER_FIRE_DURATION
        return

    if enemy.laser_phase == "firing":
        damage_player_with_laser(enemy, world)
        enemy.laser_phase_timer -= dt
        if enemy.laser_phase_timer <= 0:
            enemy.laser_phase = "cooldown"
            enemy.laser_phase_timer = random_attack_delay(ENEMY_LASER_COOLDOWN)


def update_enemy_aim(enemy, player, dt):
    enemy.aim_update_timer -= dt
    if enemy.aim_update_timer <= 0:
        max_lead_time = (ENEMY_LASER_MAX_LEAD_TIME
                         if isinstance(enemy, HitscanEnemy) else MAX_LEAD_TIME)
        enemy.aim_target_position = predict_player_position(enemy, player, max_lead_time)
        target_x = enemy.aim_target_position[0] - enemy.position[0]
        target_y = enemy.aim_target_position[1] - enemy.position[1]
        enemy.aim_target_direction = normalize(target_x, target_y)
        enemy.aim_update_timer = ENEMY_AIM_UPDATE_INTERVAL

    current_angle = math.atan2(enemy.aim_direction[1], enemy.aim_direction[0])
    target_angle = math.atan2(
        enemy.aim_target_direction[1], enemy.aim_target_direction[0]
    )
    angle_delta = (target_angle - current_angle + math.pi) % (2 * math.pi) - math.pi
    max_turn = ENEMY_AIM_TURN_RATE * dt
    turn = max(-max_turn, min(max_turn, angle_delta))
    enemy.aim_direction = (math.cos(current_angle + turn),
                           math.sin(current_angle + turn))

    aim_distance = math.hypot(
        enemy.aim_target_position[0] - enemy.position[0],
        enemy.aim_target_position[1] - enemy.position[1],
    )
    enemy.aim_target_position = (enemy.position[0] + enemy.aim_direction[0] * aim_distance,
                                 enemy.position[1] + enemy.aim_direction[1] * aim_distance)


def predict_player_position(enemy, player, max_lead_time):
    relative_x = player.position[0] - enemy.position[0]
    relative_y = player.position[1] - enemy.position[1]
    velocity_x, velocity_y = player.velocity
    intercept = intercept_time(
        relative_x, relative_y, velocity_x, velocity_y, PROJECTILE_ENEMY_VELOCITY
    )
    if intercept is not None:
        intercept = min(intercept, max_lead_time)
        relative_x += velocity_x * intercept
        relative_y += velocity_y * intercept

    return enemy.position[0] + relative_x, enemy.position[1] + relative_y


def damage_player_with_laser(enemy, world):
    player = world.player
    endpoint = ray_endpoint(enemy.position, enemy.laser_direction, world.map)
    if segment_intersects_circle(
            enemy.position, endpoint, player.position,
            player.radius + ENEMY_LASER_WIDTH / 2):
        damage_player(player, 3)

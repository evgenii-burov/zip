import pygame

from config import (
    ENEMY_FIRE_CD,
    MAX_LEAD_TIME,
    PLAYER_FIRE_CD,
    PROJECTILE_ENEMY_COLOR,
    PROJECTILE_ENEMY_RADIUS,
    PROJECTILE_ENEMY_VELOCITY,
    PROJECTILE_FRIENDLY_COLOR,
    PROJECTILE_FRIENDLY_RADIUS,
    PROJECTILE_FRIENDLY_VELOCITY,
)
from entities.projectile import Projectile
from .funcs import intercept_time, line_intersects_walls, normalize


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
    player = world.player
    if not player.active:
        return

    for enemy in world.enemies:
        if not enemy.active:
            continue

        enemy.fire_cd = max(enemy.fire_cd - dt, 0)
        if enemy.fire_cd > 0:
            continue
        if line_intersects_walls(enemy.position, player.position, world.map.walls):
            continue

        relative_x = player.position[0] - enemy.position[0]
        relative_y = player.position[1] - enemy.position[1]
        target_vx, target_vy = player.velocity
        intercept = intercept_time(
            relative_x, relative_y, target_vx, target_vy, PROJECTILE_ENEMY_VELOCITY
        )
        if intercept is not None:
            intercept = min(intercept, MAX_LEAD_TIME)
            relative_x += target_vx * intercept
            relative_y += target_vy * intercept

        dx, dy = normalize(relative_x, relative_y)
        world.enemy_projectiles.append(Projectile(
            pos0=enemy.position,
            radius=PROJECTILE_ENEMY_RADIUS,
            velocity=(dx * PROJECTILE_ENEMY_VELOCITY,
                      dy * PROJECTILE_ENEMY_VELOCITY),
            color=PROJECTILE_ENEMY_COLOR,
        ))
        enemy.fire_cd = ENEMY_FIRE_CD

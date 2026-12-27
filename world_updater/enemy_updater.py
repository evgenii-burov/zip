import math
import random

from config import (
    ENEMY_DESIRED_DISTANCE,
    ENEMY_PAIN_TIME,
    ENEMY_SEPARATION_DISTANCE,
    ENEMY_SEPARATION_STRENGTH,
    ENEMY_TACTICS,
    ENEMY_TACTICS_RANDOM,
    ENEMY_TACTIC_CHANGE_INTERVAL,
    ENEMY_TACTIC_RANDOM_INTERVAL,
    ENEMY_VELOCITY,
)
from .funcs import distance, move_circle, normalize


def update_enemies(world, dt):
    remove_inactive(world)
    update_pain_time(world, dt)
    set_enemy_velocities(world, dt)
    move_enemies(world, dt)


def set_enemy_velocities(world, dt):
    # Calculate all directions from the same positions before moving anyone.
    enemies = world.enemies
    for index, enemy in enumerate(enemies):
        if getattr(enemy, "laser_phase", "cooldown") != "cooldown":
            enemy.velocity = (0, 0)
            continue
        update_tactic(enemy, dt)
        tactical_direction = get_tactical_direction(enemy, world.player.position)
        separation_direction = get_separation_direction(enemy, index, enemies)

        direction = normalize(
            tactical_direction[0] + separation_direction[0] * ENEMY_SEPARATION_STRENGTH,
            tactical_direction[1] + separation_direction[1] * ENEMY_SEPARATION_STRENGTH,
        )
        enemy.velocity = (direction[0] * ENEMY_VELOCITY,
                          direction[1] * ENEMY_VELOCITY)


def update_tactic(enemy, dt):
    enemy.tactic_timer -= dt
    if enemy.tactic is not None and enemy.tactic_timer > 0:
        return

    if ENEMY_TACTICS_RANDOM:
        choices = [tactic for tactic in ENEMY_TACTICS if tactic != enemy.tactic]
        enemy.tactic = random.choice(choices)
        enemy.tactic_timer = random.uniform(*ENEMY_TACTIC_RANDOM_INTERVAL)
    else:
        if enemy.tactic is None:
            enemy.tactic_index %= len(ENEMY_TACTICS)
        else:
            enemy.tactic_index = (enemy.tactic_index + 1) % len(ENEMY_TACTICS)
        enemy.tactic = ENEMY_TACTICS[enemy.tactic_index]
        enemy.tactic_timer = ENEMY_TACTIC_CHANGE_INTERVAL


def get_tactical_direction(enemy, player_position):
    dx = player_position[0] - enemy.position[0]
    dy = player_position[1] - enemy.position[1]
    player_distance = math.hypot(dx, dy)
    toward_player = normalize(dx, dy)
    range_error = max(-1.0, min(1.0,
        (player_distance - ENEMY_DESIRED_DISTANCE) / ENEMY_DESIRED_DISTANCE
    ))

    if enemy.tactic == "approach":
        return toward_player[0] * range_error, toward_player[1] * range_error

    if enemy.tactic in ("orbit_clockwise", "orbit_counterclockwise"):
        orbit_sign = 1 if enemy.tactic == "orbit_clockwise" else -1
        tangent = (-toward_player[1] * orbit_sign, toward_player[0] * orbit_sign)
        return (toward_player[0] * range_error * 0.55 + tangent[0],
                toward_player[1] * range_error * 0.55 + tangent[1])

    if enemy.tactic == "retreat":
        if player_distance < ENEMY_DESIRED_DISTANCE * 1.35:
            return -toward_player[0], -toward_player[1]
        return toward_player[0] * 0.5, toward_player[1] * 0.5

    return 0.0, 0.0


def get_separation_direction(enemy, enemy_index, enemies):
    push_x = 0.0
    push_y = 0.0

    for other_index, other in enumerate(enemies):
        if other is enemy:
            continue

        dx = enemy.position[0] - other.position[0]
        dy = enemy.position[1] - other.position[1]
        neighbor_distance = math.hypot(dx, dy)
        if neighbor_distance >= ENEMY_SEPARATION_DISTANCE:
            continue

        if neighbor_distance < 1e-6:
            # Give perfectly overlapping enemies opposite, stable escape vectors.
            pair_index = min(enemy_index, other_index) + 1
            angle = pair_index * 2.399963229728653
            sign = 1 if enemy_index < other_index else -1
            away_x, away_y = math.cos(angle) * sign, math.sin(angle) * sign
        else:
            away_x, away_y = dx / neighbor_distance, dy / neighbor_distance

        weight = (ENEMY_SEPARATION_DISTANCE - neighbor_distance) / ENEMY_SEPARATION_DISTANCE
        push_x += away_x * weight
        push_y += away_y * weight

    return push_x, push_y


def move_enemies(world, dt):
    for enemy in world.enemies:
        enemy.position = move_circle(enemy.position, enemy.velocity, dt, enemy.radius, world)


def update_pain_time(world, dt):
    for enemy in world.enemies:
        enemy.pain_time = max(enemy.pain_time - dt, 0)


def remove_inactive(world):
    world.enemies = [enemy for enemy in world.enemies if enemy.active]

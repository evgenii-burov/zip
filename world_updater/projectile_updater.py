from config import ENEMY_PAIN_TIME
from .funcs import damage_player, move_circle, segment_intersects_circle


def update_projectiles(world, dt):
    update_friendly_projectiles(world, dt)
    update_enemy_projectiles(world, dt)
    remove_inactive_projectiles(world)


def update_friendly_projectiles(world, dt):
    for projectile in world.friendly_projectiles:
        if not projectile.active:
            continue

        start = projectile.position
        end = move_circle(start, projectile.velocity, dt, projectile.radius, world)
        projectile.position = end

        intended_end = (start[0] + projectile.velocity[0] * dt,
                        start[1] + projectile.velocity[1] * dt)
        if not positions_match(end, intended_end):
            projectile.hp = 0
            continue

        for enemy in world.enemies:
            if enemy.active and segment_intersects_circle(
                    start, end, enemy.position, projectile.radius + enemy.radius):
                projectile.hp = 0
                enemy.hp -= 1
                enemy.pain_time = ENEMY_PAIN_TIME
                break


def update_enemy_projectiles(world, dt):
    player = world.player
    for projectile in world.enemy_projectiles:
        if not projectile.active:
            continue

        start = projectile.position
        intended_end = (start[0] + projectile.velocity[0] * dt,
                        start[1] + projectile.velocity[1] * dt)
        end = move_circle(start, projectile.velocity, dt, projectile.radius, world)
        projectile.position = end

        if not positions_match(end, intended_end):
            projectile.hp = 0
            continue
        if player.active and segment_intersects_circle(
                start, end, player.position, projectile.radius + player.radius):
            projectile.hp = 0
            damage_player(player)


def remove_inactive_projectiles(world):
    world.friendly_projectiles = [p for p in world.friendly_projectiles if p.active]
    world.enemy_projectiles = [p for p in world.enemy_projectiles if p.active]


def positions_match(actual, expected):
    return abs(actual[0] - expected[0]) <= 1e-6 and abs(actual[1] - expected[1]) <= 1e-6

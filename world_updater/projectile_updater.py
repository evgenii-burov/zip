import pygame
from entities.projectile import Projectile
from config import *
from .funcs import *

def update_projectiles(world, keys, dt):
    move_projectiles(world, dt)
    remove_inactive(world, dt)
    add_projectile(world, keys, dt)

def remove_inactive(world, dt):
    projectiles_cleaned = []
    for projectile in world.friendly_projectiles:
        if projectile.active:
            projectiles_cleaned.append(projectile)
    world.friendly_projectiles = projectiles_cleaned

def add_projectile(world, keys, dt):
    player = world.player

    # Кулдаун стрельбы
    if player.fire_cd > 0:
        player.fire_cd = max(player.fire_cd - dt, 0)
    # Если кулдаун ещё не истёк — не стреляем
    if player.fire_cd > 0:
        return

    # Направление из 8 вариантов через булеву арифметику.
    # dx = right - left, dy = down - up (True=1, False=0)
    dx = int(keys[pygame.K_RIGHT]) - int(keys[pygame.K_LEFT])
    dy = int(keys[pygame.K_DOWN])  - int(keys[pygame.K_UP])

    # Никакие стрелки не нажаты — снаряд не добавляем
    if dx == 0 and dy == 0:
        return

    direction = (dx, dy)

    # Нормализованная скорость (диагональ не быстрее)
    speed = PROJECTILE_FRIENDLY_VELOCITY
    # корень из 2 для диагонали
    norm = (2 ** 0.5) if (dx != 0 and dy != 0) else 1.0
    velocity = (dx * speed / norm, dy * speed / norm)

    projectile = Projectile(
        pos0=player.position,
        radius=PROJECTILE_FRIENDLY_RADIUS,
        velocity=velocity,
        color=PROJECTILE_FRIENDLY_COLOR,
    )
    world.friendly_projectiles.append(projectile)

    # Перезапускаем кулдаун
    player.fire_cd = PLAYER_FIRE_CD

def move_projectiles(world, dt):
    for projectile in world.friendly_projectiles:
        if not projectile.active:
            continue

        velocity = projectile.velocity
        pos0 = projectile.position
        pos1 = (pos0[0] + velocity[0] * dt, pos0[1] + velocity[1] * dt)

        new_x_actual, new_y_actual = check_circle_movement_obstacle_collisions(
            pos0, pos1, projectile.radius, world
        )
        if new_x_actual != pos1[0] or new_y_actual != pos1[1]:
            projectile.active = False

        projectile.position = (new_x_actual, new_y_actual)

        # Проверка столкновений с противниками
        if not projectile.active:
            continue

        for enemy in world.enemies:
            if not enemy.active:
                continue
            if circles_collide(
                projectile.position, projectile.radius,
                enemy.position, enemy.radius,
            ):
                projectile.active = False
                enemy.hp-=1
                enemy.pain_time = ENEMY_PAIN_TIME
                if enemy.hp < 1:
                    enemy.active = False
                break
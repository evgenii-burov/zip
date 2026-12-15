import pygame
from entities.projectile import Projectile
from config import *
from .funcs import *
import math

def update_projectiles(world, keys, dt):
    move_friendly_projectiles(world, dt)
    move_enemy_projectiles(world, dt)
    remove_inactive(world, dt)
    add_friendly_projectile(world, keys, dt)
    add_enemy_projectiles(world, dt)

def remove_inactive(world, dt):
    projectiles_cleaned = []
    for projectile in world.friendly_projectiles:
        if projectile.active:
            projectiles_cleaned.append(projectile)
    world.friendly_projectiles = projectiles_cleaned
    projectiles_cleaned = []
    for projectile in world.enemy_projectiles:
        if projectile.active:
            projectiles_cleaned.append(projectile)
    world.enemy_projectiles = projectiles_cleaned

def add_enemy_projectiles(world, dt):
    for enemy in world.enemies:
    
        # Кулдаун стрельбы
        if enemy.fire_cd > 0:
            enemy.fire_cd = max(enemy.fire_cd - dt, 0)
        # Если кулдаун ещё не истёк — не стреляем
        if enemy.fire_cd > 0:
            continue
        x1, y1 = world.player.position
        x2, y2 = enemy.position
        vx, vy = world.player.velocity

        # Проверка, перекрыта ли линия огня стеной
        if line_intersects_walls((x1, y1), (x2, y2), world.map.walls):
            continue
        
        px = world.player.position[0] - enemy.position[0]
        py = world.player.position[1] - enemy.position[1]
        vx, vy = world.player.velocity

        speed = PROJECTILE_ENEMY_VELOCITY
        t = intercept_time(px, py, vx, vy, speed)

        if t is None:
            aim_x, aim_y = px, py                  # стреляем в текущую позицию
        else:
            t = min(t, MAX_LEAD_TIME)
            aim_x, aim_y = px + vx * t, py + vy * t

        # aim_x, aim_y уже относительно врага, это и есть направление
        nx, ny = normalize(aim_x, aim_y)
        velocity = (nx * speed, ny * speed)        # пиксели/с, без dt
        projectile = Projectile(
            pos0=enemy.position,
            radius=PROJECTILE_ENEMY_RADIUS,
            velocity=velocity,
            color=PROJECTILE_ENEMY_COLOR,
        )
        world.enemy_projectiles.append(projectile)

        # Перезапускаем кулдаун
        enemy.fire_cd = ENEMY_FIRE_CD

def add_friendly_projectile(world, keys, dt):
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

    # Нормализованная скорость (диагональ не быстрее)
    speed = PROJECTILE_FRIENDLY_VELOCITY
    # корень из 2 для диагонали
    dx, dy = normalize(dx, dy)
    velocity = (dx * speed, dy * speed)

    projectile = Projectile(
        pos0=player.position,
        radius=PROJECTILE_FRIENDLY_RADIUS,
        velocity=velocity,
        color=PROJECTILE_FRIENDLY_COLOR,
    )
    world.friendly_projectiles.append(projectile)

    # Перезапускаем кулдаун
    player.fire_cd = PLAYER_FIRE_CD

def move_enemy_projectiles(world, dt):
    for projectile in world.enemy_projectiles:
        if not projectile.active:
            continue

        velocity = projectile.velocity
        pos0 = projectile.position
        pos1 = (pos0[0] + velocity[0] * dt, pos0[1] + velocity[1] * dt)

        new_x_actual, new_y_actual = check_circle_movement_obstacle_collisions(
            pos0, pos1, projectile.radius, world
        )
        if new_x_actual != pos1[0] or new_y_actual != pos1[1]:
            projectile.hp -= 1

        projectile.position = (new_x_actual, new_y_actual)

        if not projectile.active:
            continue

        player = world.player
        
        if circles_collide(
            projectile.position, projectile.radius,
            player.position, player.radius,
        ):
            projectile.hp -= 1
            player.hp -= 1

def move_friendly_projectiles(world, dt):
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
            projectile.hp -= 1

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
                projectile.hp-=1
                enemy.hp-=1
                enemy.pain_time = ENEMY_PAIN_TIME
                break
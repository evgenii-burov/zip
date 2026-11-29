from config import *
from .funcs import check_circle_movement_obstacle_collisions
import pygame

def update_player(keys, world, dt):
    if world.player.blink_cd > 0:
        world.player.blink_cd = max(world.player.blink_cd-dt, 0)
    move_player(keys, world, dt)
    if world.player.blink_cd > 0:
        return
    blink_player(keys, world, dt)

def move_player(keys, world, dt):
    player = world.player

    direction = pygame.math.Vector2(
        keys[pygame.K_d] - keys[pygame.K_a],
        keys[pygame.K_s] - keys[pygame.K_w],
    )
    if direction.length_squared() > 0:
        direction.normalize_ip()

    target_x = direction.x * PLAYER_MAX_VELOCITY
    target_y = direction.y * PLAYER_MAX_VELOCITY

    blend = min(PLAYER_RESPONSIVENESS * dt, 1)
    velocity_x = player.velocity[0] + (target_x - player.velocity[0]) * blend
    velocity_y = player.velocity[1] + (target_y - player.velocity[1]) * blend

    new_x = player.position[0] + velocity_x * dt
    new_y = player.position[1] + velocity_y * dt

    new_x_actual, new_y_actual = check_circle_movement_obstacle_collisions(
        player.position, (new_x, new_y), player.radius, world
    )
    if new_x_actual != new_x or new_y_actual != new_y:
        velocity_x = 0
        velocity_y = 0

    player.velocity = (velocity_x, velocity_y)
    player.position = (new_x_actual, new_y_actual)

def blink_player(keys, world, dt):
    # Блинк по удержанию пробела — вызывается каждый кадр.
    # Позже заменишь на кулдаун/нажатие.
    if not keys[pygame.K_SPACE]:
        return

    player = world.player

    # Направление блинка — из тех же клавиш, что и движение (8 направлений).
    direction = pygame.math.Vector2(
        keys[pygame.K_d] - keys[pygame.K_a],
        keys[pygame.K_s] - keys[pygame.K_w],
    )

    # Если ничего не нажато — блинк вперёд по текущей скорости,
    # либо вправо по умолчанию, если игрок стоит.
    if direction.length_squared() == 0:
        vel = pygame.math.Vector2(player.velocity)
        if vel.length_squared() > 0:
            direction = vel
        else:
            direction = pygame.math.Vector2(1, 0)

    # Нормализация -> чётко 8 направлений (по диагонали тоже одинаковая длина).
    direction.normalize_ip()

    start = player.position
    target = (
        start[0] + direction.x * player.blink_distance,
        start[1] + direction.y * player.blink_distance,
    )

    # Пытаемся переместиться в конечную точку.
    # check_circle_movement_obstacle_collisions вернёт либо target,
    # либо упрётся в стену и вернёт точку контакта.
    new_x, new_y = check_circle_movement_obstacle_collisions(
        start, target, player.radius, world
    )

    # Если конечная точка занята стеной — блинк не удался.
    # Сравниваем с target с допуском (float).
    if abs(new_x - target[0]) > 1e-6 or abs(new_y - target[1]) > 1e-6:
        return  # в конечной точке стена — ничего не делаем

    player.position = (new_x, new_y)
    player.velocity = (0, 0)  # сбрасываем импульс после телепорта

    player.blink_cd = PLAYER_BLINK_CD
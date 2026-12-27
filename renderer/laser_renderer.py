import pygame

from config import (
    ENEMY_LASER_AIM_COLOR,
    ENEMY_LASER_COLOR,
    ENEMY_LASER_WARNING_BLINK_INTERVAL,
    ENEMY_LASER_WARNING_COLOR,
    ENEMY_LASER_WARNING_DURATION,
    ENEMY_LASER_WIDTH,
)
from world_updater.funcs import ray_endpoint


def render_enemy_lasers(enemies, map, surface, camera_offset=(0, 0)):
    camera_x, camera_y = camera_offset
    for enemy in enemies:
        phase = getattr(enemy, "laser_phase", None)
        if phase not in ("aiming", "warning", "firing"):
            continue

        ray_end = ray_endpoint(enemy.position, enemy.laser_direction, map)
        if phase == "aiming":
            color = ENEMY_LASER_AIM_COLOR
            width = 2
        elif phase == "warning":
            elapsed = ENEMY_LASER_WARNING_DURATION - enemy.laser_phase_timer
            blink_on = int(max(0, elapsed) / ENEMY_LASER_WARNING_BLINK_INTERVAL) % 2 == 0
            if not blink_on:
                continue
            color = ENEMY_LASER_WARNING_COLOR
            width = 3
        elif phase == "firing":
            color = ENEMY_LASER_COLOR
            width = ENEMY_LASER_WIDTH
        else:
            continue

        start_screen = (round(enemy.position[0] - camera_x),
                        round(enemy.position[1] - camera_y))
        end_screen = (round(ray_end[0] - camera_x), round(ray_end[1] - camera_y))
        pygame.draw.line(surface, color, start_screen, end_screen, width)

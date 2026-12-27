from .funcs import render_circle
from config import *

def render_enemies(enemies, dt, surface, camera_offset=(0, 0)):
    for enemy in enemies:
        if enemy.pain_time > 0:
                enemy.color = ENEMY_PAIN_COLOR
        else:
            enemy.color = ENEMY_COLOR

        render_circle(
        surface,
        enemy.color,
        enemy.position,
        enemy.radius,
        camera_offset
    )

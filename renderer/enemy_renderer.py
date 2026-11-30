from .funcs import render_circle

def render_enemies(enemies, dt, surface):
    for enemy in enemies:
        render_circle(
        surface,
        enemy.color,
        enemy.position,
        enemy.radius
    )
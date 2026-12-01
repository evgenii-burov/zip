from config import *
from .funcs import render_circle

def render_projectiles(world, dt, surface):
    render_friendly_projectiles(world, surface)
    render_enemy_projectiles(world, surface)

def render_enemy_projectiles(world, surface):
    for projectile in world.enemy_projectiles:
        render_circle(surface, projectile.color, projectile.position, projectile.radius)

def render_friendly_projectiles(world, surface):
    for projectile in world.friendly_projectiles:
        render_circle(surface, projectile.color, projectile.position, projectile.radius)
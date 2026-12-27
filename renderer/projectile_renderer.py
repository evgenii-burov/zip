from config import *
from .funcs import render_circle

def render_projectiles(world, dt, surface, camera_offset=(0, 0)):
    render_friendly_projectiles(world, surface, camera_offset)
    render_enemy_projectiles(world, surface, camera_offset)

def render_enemy_projectiles(world, surface, camera_offset=(0, 0)):
    for projectile in world.enemy_projectiles:
        render_circle(surface, projectile.color, projectile.position, projectile.radius, camera_offset)

def render_friendly_projectiles(world, surface, camera_offset=(0, 0)):
    for projectile in world.friendly_projectiles:
        render_circle(surface, projectile.color, projectile.position, projectile.radius, camera_offset)

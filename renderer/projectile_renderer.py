from config import *
from .funcs import render_circle

def render_projectiles(world,dt, surface):
    render_friendly_projectiles(world, dt, surface)

def render_friendly_projectiles(world, dt, surface):
    for projectile in world.friendly_projectiles:
        render_circle(surface, projectile.color, projectile.position, projectile.radius)
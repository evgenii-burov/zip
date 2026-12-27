from config import *
import pygame
from .player_renderer import render_player
from .map_renderer import render_map
from .enemy_renderer import render_enemies
from .projectile_renderer import render_projectiles
from .camera import get_camera_offset

def render(world, dt, surface):
    camera_offset = get_camera_offset(world, surface)
    render_map(world.map, dt, surface, camera_offset)
    render_player(world.player, dt, surface, camera_offset)
    render_enemies(world.enemies, dt, surface, camera_offset)
    render_projectiles(world, dt, surface, camera_offset)
    # render_hud(world, dt, surface)

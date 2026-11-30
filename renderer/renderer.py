from config import *
import pygame
from .player_renderer import render_player
from .map_renderer import render_map
from .enemy_renderer import render_enemies

def render(world, dt, surface):
    render_map(world.map, dt, surface)
    render_player(world.player, dt, surface)
    render_enemies(world.enemies, dt, surface)
from .funcs import render_circle
import math
from config import *
import pygame

def render_player(player, dt, surface):
    
    draw_blink_cd_centered(surface, player)

    render_circle(
        surface,
        player.color,
        player.position,
        player.radius
    )

def get_blink_cd_width(player, max_width):
    progress = max(0.0, min(1.0, player.blink_cd / PLAYER_BLINK_CD))
    return int(max_width * progress)

def draw_blink_cd_centered(surface, player):
    width = 40
    height = 4

    current_width = get_blink_cd_width(player, width)

    x = int(player.position[0] - current_width / 2)
    y = int(player.position[1] - player.radius - 10)

    pygame.draw.rect(
        surface,
        PLAYER_BLINK_CD_COLOR,
        (x, y, current_width, height)
    )
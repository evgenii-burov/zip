from .funcs import render_circle
import math
from config import *

def render_player(player, dt, surface):
    if math.sin(player.blink_cd*PLAYER_CD_INDICATION_FREQUENCY)>0:
        player.color = PLAYER_INDICATION_COLOR
    else:
        player.color = PLAYER_COLOR
        
    render_circle(
        surface,
        player.color,
        player.position,
        player.radius
    )
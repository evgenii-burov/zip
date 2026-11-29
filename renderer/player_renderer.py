from .funcs import render_circle

def render_player(player, dt, surface):
    render_circle(
        surface,
        player.color,
        player.position,
        player.radius
    )
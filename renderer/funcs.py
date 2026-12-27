import pygame

def render_circle(surface, color, position, radius, camera_offset=(0, 0)):
    pygame.draw.circle(surface,
                        color,
                        (round(position[0] - camera_offset[0]), round(position[1] - camera_offset[1])),
                        radius)

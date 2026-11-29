import pygame

def render_circle(surface, color, position, radius):
    pygame.draw.circle(surface,
                        color,
                        position,
                        radius)
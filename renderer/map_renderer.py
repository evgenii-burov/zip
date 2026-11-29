from config import *
import pygame

def render_map(map, dt, surface):
    pygame.draw.rect(
        surface,
        map.color,
        pygame.Rect(0, 0, map.width, map.height))
    # Horizontal lines
    for y in range(map.grid_size, map.height, map.grid_size):
        pygame.draw.line(surface, map.line_color, (0, y-map.line_width//2), (map.width, y-map.line_width//2), map.line_width)
    # Vertical lines
    for x in range(map.grid_size, map.width, map.grid_size):
        pygame.draw.line(surface, map.line_color, (x-map.line_width//2, 0), (x-map.line_width//2, map.height), map.line_width)

    for wall in map.walls:
        pygame.draw.rect(
                surface,
                WALL_COLOR,
                pygame.Rect(wall.top_left[0], wall.top_left[1], map.grid_size, map.grid_size))
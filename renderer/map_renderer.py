from config import *
import pygame

def render_map(map, dt, surface, camera_offset=(0, 0)):
    camera_x, camera_y = camera_offset
    surface.fill(map.color)
    # Horizontal lines
    first_y = max(0, int(camera_y // map.grid_size)) * map.grid_size
    for y in range(first_y, map.height, map.grid_size):
        screen_y = y - camera_y
        if 0 <= screen_y < surface.get_height():
            pygame.draw.line(surface, map.line_color, (0, int(screen_y-map.line_width//2)), (surface.get_width(), int(screen_y-map.line_width//2)), map.line_width)
    # Vertical lines
    first_x = max(0, int(camera_x // map.grid_size)) * map.grid_size
    for x in range(first_x, map.width, map.grid_size):
        screen_x = x - camera_x
        if 0 <= screen_x < surface.get_width():
            pygame.draw.line(surface, map.line_color, (int(screen_x-map.line_width//2), 0), (int(screen_x-map.line_width//2), surface.get_height()), map.line_width)

    for wall in map.walls:
        pygame.draw.rect(
                surface,
                OUTSIDE_COLOR if wall.outside else WALL_COLOR,
                pygame.Rect(int(wall.top_left[0] - camera_x), int(wall.top_left[1] - camera_y), map.grid_size, map.grid_size))

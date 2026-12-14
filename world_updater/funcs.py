import pygame

from world.world import World
from world.map import Map
import math

def circles_collide(pos_a, radius_a, pos_b, radius_b):
    """Проверяет столкновение двух кружков."""
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    r_sum = radius_a + radius_b
    return dx * dx + dy * dy <= r_sum * r_sum

def lines_intersect(p1, p2, p3, p4):
    """Проверяет пересечение двух отрезков."""
    def orientation(p, q, r):
        val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
        if val == 0:
            return 0  # collinear
        return 1 if val > 0 else 2  # clock or counterclock wise

    o1 = orientation(p1, p2, p3)
    o2 = orientation(p1, p2, p4)
    o3 = orientation(p3, p4, p1)
    o4 = orientation(p3, p4, p2)

    if o1 != o2 and o3 != o4:
        return True

    return False

def line_intersects_rect(start, end, rect):
    """Проверяет пересечение линии и прямоугольника."""
    x1, y1 = start
    x2, y2 = end

    # Проверяем пересечение с каждой стороной прямоугольника
    rect_lines = [
        ((rect.left, rect.top), (rect.right, rect.top)),  # верхняя сторона
        ((rect.right, rect.top), (rect.right, rect.bottom)),  # правая сторона
        ((rect.right, rect.bottom), (rect.left, rect.bottom)),  # нижняя сторона
        ((rect.left, rect.bottom), (rect.left, rect.top)),  # левая сторона
    ]

    for line_start, line_end in rect_lines:
        if lines_intersect(start, end, line_start, line_end):
            return True

    return False

def line_intersects_walls(start, end, walls):
    for wall in walls:
        rect = pygame.Rect(wall.top_left[0], wall.top_left[1], wall.size[0], wall.size[1])
        if line_intersects_rect(start, end, rect):
            return True
    return False

def check_circle_movement_obstacle_collisions(
        pos0,
        pos1,
        radius,
        world
):
    '''Checks if a circle in motion would collide with the map itself,
        returns actual end position'''
    new_x, new_y = pos1

    # walls collision
    for wall in world.map.walls:
        wall_x, wall_y = wall.top_left
        grid = world.map.grid_size

        closest_x = max(wall_x, min(new_x, wall_x + grid))
        closest_y = max(wall_y, min(new_y, wall_y + grid))
        dx = new_x - closest_x
        dy = new_y - closest_y

        if dx * dx + dy * dy < radius * radius:
            # push the circle out along the axis of least penetration
            overlap_x = radius - abs(dx)
            overlap_y = radius - abs(dy)
            if overlap_x < overlap_y:
                if dx > 0:
                    new_x = closest_x + radius
                else:
                    new_x = closest_x - radius
            else:
                if dy > 0:
                    new_y = closest_y + radius
                else:
                    new_y = closest_y - radius

    # left and right
    if new_x - radius < world.map.border_left:
        new_x = world.map.border_left + radius
    elif new_x + radius > world.map.border_right:
        new_x = world.map.border_right - radius

    # up and down
    if new_y - radius < world.map.border_up:
        new_y = world.map.border_up + radius
    elif new_y + radius > world.map.border_down:
        new_y = world.map.border_down - radius

    return (new_x, new_y)

def normalize(x, y):
    length = math.hypot(x, y)
    if length == 0:
        return 0.0, 0.0
    return x / length, y / length

def distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2-y1)**2)

def intercept_time(px, py, vx, vy, s):
    """px, py: позиция цели относительно стрелка. Возвращает t > 0 или None."""
    a = vx*vx + vy*vy - s*s
    b = 2 * (px*vx + py*vy)
    c = px*px + py*py

    if abs(a) < 1e-9:                    # скорости равны: уравнение линейное
        if abs(b) < 1e-9:
            return None
        t = -c / b
        return t if t > 0 else None

    disc = b*b - 4*a*c
    if disc < 0:
        return None                      # перехват невозможен

    root = math.sqrt(disc)
    roots = [(-b - root) / (2*a), (-b + root) / (2*a)]
    positive = [t for t in roots if t > 0]
    return min(positive) if positive else None
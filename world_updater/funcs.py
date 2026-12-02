from world.world import World
from world.map import Map
import math

def circles_collide(pos_a, radius_a, pos_b, radius_b):
    """Проверяет столкновение двух кружков."""
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    r_sum = radius_a + radius_b
    return dx * dx + dy * dy <= r_sum * r_sum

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
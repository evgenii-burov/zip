import math
from config import PLAYER_DAMAGE_INVULNERABILITY


def circles_collide(pos_a, radius_a, pos_b, radius_b):
    dx = pos_a[0] - pos_b[0]
    dy = pos_a[1] - pos_b[1]
    radius_sum = radius_a + radius_b
    return dx * dx + dy * dy <= radius_sum * radius_sum


def segment_intersects_circle(start, end, center, radius):
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    length_squared = dx * dx + dy * dy
    if length_squared == 0:
        return circles_collide(start, 0, center, radius)

    projection = ((center[0] - start[0]) * dx + (center[1] - start[1]) * dy) / length_squared
    projection = max(0.0, min(1.0, projection))
    closest = (start[0] + projection * dx, start[1] + projection * dy)
    return circles_collide(closest, 0, center, radius)


def line_intersects_walls(start, end, walls):
    # Liang-Barsky clipping handles crossings, endpoints inside, and edge contact.
    for wall in walls:
        left, top = wall.top_left
        width, height = wall.size
        right, bottom = left + width, top + height
        dx, dy = end[0] - start[0], end[1] - start[1]
        t_min, t_max = 0.0, 1.0
        for p, q in ((-dx, start[0] - left), (dx, right - start[0]),
                     (-dy, start[1] - top), (dy, bottom - start[1])):
            if p == 0:
                if q < 0:
                    break
                continue
            t = q / p
            if p < 0:
                t_min = max(t_min, t)
            else:
                t_max = min(t_max, t)
            if t_min > t_max:
                break
        else:
            return True
    return False


def ray_endpoint(origin, direction, map):
    """Return the first wall or map edge hit by a normalized ray."""
    candidates = []
    if direction[0] > 0:
        candidates.append((map.border_right - origin[0]) / direction[0])
    elif direction[0] < 0:
        candidates.append((map.border_left - origin[0]) / direction[0])
    if direction[1] > 0:
        candidates.append((map.border_down - origin[1]) / direction[1])
    elif direction[1] < 0:
        candidates.append((map.border_up - origin[1]) / direction[1])
    max_distance = min((value for value in candidates if value >= 0), default=0.0)

    for wall in map.walls:
        left, top = wall.top_left
        right, bottom = left + wall.size[0], top + wall.size[1]
        t_min, t_max = 0.0, max_distance
        for ray_origin, ray_direction, lower, upper in (
                (origin[0], direction[0], left, right),
                (origin[1], direction[1], top, bottom)):
            if abs(ray_direction) < 1e-12:
                if ray_origin < lower or ray_origin > upper:
                    t_max = -1
                    break
                continue
            t1 = (lower - ray_origin) / ray_direction
            t2 = (upper - ray_origin) / ray_direction
            t_min = max(t_min, min(t1, t2))
            t_max = min(t_max, max(t1, t2))
            if t_min > t_max:
                break
        else:
            if t_max >= 0:
                max_distance = min(max_distance, max(0.0, t_min))

    return (origin[0] + direction[0] * max_distance,
            origin[1] + direction[1] * max_distance)


def damage_player(player, amount=1):
    if not player.active or player.invulnerability_time > 0:
        return False
    player.hp -= amount
    player.invulnerability_time = PLAYER_DAMAGE_INVULNERABILITY
    return True


def circle_overlaps_wall(position, radius, wall):
    wall_x, wall_y = wall.top_left
    wall_width, wall_height = wall.size
    closest_x = max(wall_x, min(position[0], wall_x + wall_width))
    closest_y = max(wall_y, min(position[1], wall_y + wall_height))
    dx = position[0] - closest_x
    dy = position[1] - closest_y
    return dx * dx + dy * dy < radius * radius


def circle_position_is_clear(position, radius, world):
    map = world.map
    if (position[0] - radius < map.border_left or position[0] + radius > map.border_right
            or position[1] - radius < map.border_up or position[1] + radius > map.border_down):
        return False
    return not any(circle_overlaps_wall(position, radius, wall) for wall in map.walls)


def move_circle(position, velocity, dt, radius, world):
    """Move a circle in small axis-separated steps, allowing wall sliding."""
    start = position
    distance = math.hypot(velocity[0] * dt, velocity[1] * dt)
    max_step = max(1.0, radius * 0.5)
    steps = max(1, math.ceil(distance / max_step))
    step_x = velocity[0] * dt / steps
    step_y = velocity[1] * dt / steps
    x, y = start

    for _ in range(steps):
        candidate_x = (x + step_x, y)
        if circle_position_is_clear(candidate_x, radius, world):
            x = candidate_x[0]
        candidate_y = (x, y + step_y)
        if circle_position_is_clear(candidate_y, radius, world):
            y = candidate_y[1]

    return x, y


def check_circle_movement_obstacle_collisions(pos0, pos1, radius, world):
    """Return the requested position only when the full circle fits there."""
    if circle_position_is_clear(pos1, radius, world):
        return pos1
    return pos0


def normalize(x, y):
    length = math.hypot(x, y)
    if length == 0:
        return 0.0, 0.0
    return x / length, y / length


def distance(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)


def intercept_time(px, py, vx, vy, projectile_speed):
    """Return the first positive intercept time, if a moving target can be hit."""
    a = vx * vx + vy * vy - projectile_speed * projectile_speed
    b = 2 * (px * vx + py * vy)
    c = px * px + py * py

    if abs(a) < 1e-9:
        if abs(b) < 1e-9:
            return None
        t = -c / b
        return t if t > 0 else None

    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return None

    root = math.sqrt(discriminant)
    positive = [t for t in ((-b - root) / (2 * a), (-b + root) / (2 * a)) if t > 0]
    return min(positive) if positive else None

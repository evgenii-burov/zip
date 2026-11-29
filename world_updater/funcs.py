from world.world import World
from world.map import Map

def check_circle_movement_obstacle_collisions(
        pos0,
        pos1,
        radius,
        world
        ):
        '''Checks if a circle in motion would collide with the map itself,
            returns actual end position'''
        new_x, new_y = pos1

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
from config import *
from .funcs import *
import random

def update_enemies(world, dt):
    remove_inactive(world, dt)
    update_pain_time(world, dt)
    set_enemy_velocity(world, dt)
    move_enemies(world, dt)

def set_enemy_velocity(world, dt):
    for enemy in world.enemies:
        if enemy.move_cd > 0:
            enemy.move_cd = max(enemy.move_cd - dt, 0)
            continue

        x1,y1 = enemy.position
        x2, y2 = world.player.position
        if distance(x1, y1, x2, y2) > ENEMY_DESIRED_DISTANCE:
            offset = random.random() * ENEMY_DESIRED_DISTANCE * (2*random.randint(0,1) - 1)
            direction = (x2-x1, y2-y1)
            direction = normalize(direction[0], direction[1])

            orthogonal = (-direction[1], direction[0])
            desired_position = (x2 + orthogonal[0]*offset, y2 + orthogonal[1]*offset)

            desired_direction = (desired_position[0]-x1, desired_position[1]-y1)
            desired_direction = normalize(desired_direction[0], desired_direction[1])

            enemy.velocity = (desired_direction[0]*ENEMY_VELOCITY, desired_direction[1]*ENEMY_VELOCITY)

        enemy.move_cd = ENEMY_MOVE_CD

def move_enemies(world, dt):
    for enemy in world.enemies:
        x1,y1 = enemy.position
        new_x, new_y = (x1 + enemy.velocity[0]*dt, y1 + enemy.velocity[1]*dt)
        enemy.position = check_circle_movement_obstacle_collisions((x1, y1), (new_x, new_y), enemy.radius, world)

def update_pain_time(world, dt):
    for enemy in world.enemies:
        enemy.pain_time = max(enemy.pain_time - dt, 0)

def remove_inactive(world, dt):
    enemies_cleaned = []
    for enemy in world.enemies:
        if enemy.active:
            enemies_cleaned.append(enemy)
    world.enemies = enemies_cleaned
    
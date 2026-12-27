from config import ENEMY_DESIRED_DISTANCE, ENEMY_MOVE_CD, ENEMY_VELOCITY
from .funcs import distance, move_circle, normalize
import random

def update_enemies(world, dt):
    remove_inactive(world)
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
        enemy.position = move_circle(enemy.position, enemy.velocity, dt, enemy.radius, world)

def update_pain_time(world, dt):
    for enemy in world.enemies:
        enemy.pain_time = max(enemy.pain_time - dt, 0)

def remove_inactive(world):
    enemies_cleaned = []
    for enemy in world.enemies:
        if enemy.active:
            enemies_cleaned.append(enemy)
    world.enemies = enemies_cleaned

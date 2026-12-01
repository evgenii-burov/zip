from config import *

def update_enemies(world, dt):
    remove_inactive(world, dt)
    update_pain_time(world, dt)

def update_pain_time(world, dt):
    for enemy in world.enemies:
        enemy.pain_time = max(enemy.pain_time - dt, 0)

def remove_inactive(world, dt):
    enemies_cleaned = []
    for enemy in world.enemies:
        if enemy.active:
            enemies_cleaned.append(enemy)
    world.enemies = enemies_cleaned
    
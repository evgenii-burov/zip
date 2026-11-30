from config import *

def update_enemies(world, dt):
    remove_inactive(world, dt)

def remove_inactive(world, dt):
    enemies_cleaned = []
    for enemy in world.enemies:
        if enemy.active:
            enemies_cleaned.append(enemy)
    world.enemies = enemies_cleaned
    
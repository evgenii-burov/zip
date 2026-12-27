from config import *
from .map import Map
from entities.player import Player
from .wall import Wall
from .hud import HUD
import pygame
from entities.hitscan_enemy import HitscanEnemy
from entities.projectile_enemy import ProjectileEnemy
from random import randint
from .hud import HUD

class World:
    def __init__(self):
        self.map = Map()
        self.player = Player()
        self.friendly_projectiles = []
        self.enemy_projectiles = []
        self.enemies = []
        self.HUD = HUD((SCREEN_WIDTH, SCREEN_HEIGHT))
        self._init_world()
    
    def _init_world(self):
        room_to_open = f'rooms/room{randint(4, 6)}.txt'
        with open(room_to_open, encoding='utf-8-sig') as input_file:
            lines = [line.rstrip('\r\n') for line in input_file]
            map_rows = [line for line in lines if line]
            map_width = max((len(line) for line in map_rows), default=1)
            self.map.width = map_width * GRID_SIZE
            self.map.height = len(map_rows) * GRID_SIZE
            self.map.border_right = self.map.width
            self.map.border_down = self.map.height

            for y, line in enumerate(map_rows):
                for x, symbol in enumerate(line):
                    if symbol in ('#', 'X'):
                        self.map.walls.append(Wall(
                            (x * GRID_SIZE, y * GRID_SIZE), outside=symbol == 'X'
                        ))
                    if symbol == 'E':
                        enemy_position = (x*GRID_SIZE + GRID_SIZE//2,
                                          y*GRID_SIZE + GRID_SIZE//2)
                        enemy_type = HitscanEnemy if len(self.enemies) % 2 == 0 else ProjectileEnemy
                        self.enemies.append(enemy_type(
                            enemy_position, tactic_index=len(self.enemies)
                        ))
                    if symbol == 'P':
                        self.player.position = ((x*GRID_SIZE + GRID_SIZE//2, y*GRID_SIZE + GRID_SIZE//2))

from config import *
from .map import Map
from entities.player import Player
from .wall import Wall
from .hud import HUD
import pygame
from entities.enemy import Enemy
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
        room_to_open = f'rooms/room{randint(1,3)}.txt'
        with open(room_to_open, 'r') as input_file:
            x=0
            y=0
            lines = input_file.readlines()
            for line in lines:
                for symbol in line:
                    if symbol == '#':
                        self.map.walls.append(Wall((x*GRID_SIZE, y*GRID_SIZE)))
                    if symbol == 'E':
                        self.enemies.append(Enemy((x*GRID_SIZE + GRID_SIZE//2, y*GRID_SIZE + GRID_SIZE//2)))
                    if symbol == 'P':
                        self.player.position = ((x*GRID_SIZE + GRID_SIZE//2, y*GRID_SIZE + GRID_SIZE//2))
                    x+=1
                y+=1
                x=0

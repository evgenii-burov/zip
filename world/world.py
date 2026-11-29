from config import *
from .map import Map
from entities.player import Player
from .wall import Wall
import pygame


class World:
    def __init__(self):
        self.map = Map()
        self.player = Player()
        self._init_map()
    
    def _init_map(self, room='rooms/room.txt'):
        with open(room, 'r') as input_file:
            x=0
            y=0
            lines = input_file.readlines()
            for line in lines:
                for symbol in line:
                    x+=1
                    if symbol == '#':
                        self.map.walls.append(Wall((x*GRID_SIZE, y*GRID_SIZE)))
                    else:
                        continue
                y+=1
                x=0

from .entity import Entity
from world.map import Map
from config import *
import math
import pygame

class Player(Entity):
    def __init__(self, pos0=SCREEN_CENTER, radius=PLAYER_RADIUS, velocity=(0, 0), color=PLAYER_COLOR, hp=PLAYER_HP):
        super().__init__(pos0, radius, velocity, color, hp)
        self.blink_distance = PLAYER_BLINK_DISTANCE
        self.blink_cd = 0
        self.fire_cd = 0
        self.invulnerability_time = 0

    @property
    def active(self):
        return self.hp > 0
        

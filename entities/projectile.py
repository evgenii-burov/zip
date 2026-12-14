from config import *
import pygame
from .entity import Entity

class Projectile(Entity):
    def __init__(self,
                 pos0,
                 radius=PROJECTILE_ENEMY_RADIUS,
                 velocity=PROJECTILE_ENEMY_VELOCITY,
                 color=PROJECTILE_ENEMY_COLOR,
                 hp=1):
        super().__init__(pos0, radius, velocity, color, hp)
        
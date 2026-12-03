from config import *
from .entity import Entity


class Enemy(Entity):
    def __init__(self, pos0, hp=ENEMY_HP, radius=ENEMY_RADIUS, velocity=(0,0), color=ENEMY_COLOR):
        super().__init__(pos0, radius, velocity, color)
        self.hp = hp
        self.pain_time = 0
        self.fire_cd = 0
        self.move_cd = 0
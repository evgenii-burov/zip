from config import *
from .entity import Entity


class Enemy(Entity):
    def __init__(self, pos0, hp=ENEMY_HP, radius=ENEMY_RADIUS, velocity=(0,0), color=ENEMY_COLOR,
                 tactic_index=0):
        super().__init__(pos0, radius, velocity, color, hp)
        self.pain_time = 0
        self.fire_cd = 3
        self.tactic = None
        self.tactic_timer = 0
        self.tactic_index = tactic_index
        self.aim_direction = (1.0, 0.0)
        self.aim_target_direction = (1.0, 0.0)
        self.aim_target_position = pos0
        self.aim_update_timer = 0

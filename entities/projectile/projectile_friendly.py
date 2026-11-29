import pygame
from .projectile_base import Projectile
from config import *

class ProjectileFriendly(Projectile):
    def __init__(self,
                 pos0,
                 direction,
                 velocity=PROJECTILE_FRIENDLY_VELOCITY,
                 color=PROJECTILE_FRIENDLY_COLOR,
                 radius=PROJECTILE_FRIENDLY_RADIUS):
        super().__init__(pos0, direction, velocity, color, radius)

    def update(self, dt):
        super().update(dt)

    def render(self, dt, surface):
        super().render(dt, surface)
        
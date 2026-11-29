from config import *
import pygame

class Projectile:
    def __init__(self, pos0, direction, velocity, color, radius):
        self.position = pos0
        self.direction = direction
        self.velocity = velocity
        self.color = color
        self.radius = radius

    def update(self, dt):
        self.position = (
            self.position[0]+self.velocity*self.direction[0] * dt,
            self.position[1]+self.velocity*self.direction[1] * dt)

    def render(self, dt, surface):
        pygame.draw.circle(surface, self.color, self.position, self.radius)
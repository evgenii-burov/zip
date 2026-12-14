import ctypes
import sys
from config import *
from world.world import World
from entities.player import Player
import pygame
from world_updater.updater import update
from renderer.renderer import render

class Game:
    def __init__(self):
        if sys.platform == "win32":
            try:
                ctypes.windll.shcore.SetProcessDpiAwareness(2)
            except Exception:
                ctypes.windll.user32.SetProcessDPIAware()
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
        self.clock = pygame.time.Clock()
        self.running = False
        self.world = World()
        

    def run(self):
        self.running = True
        while self.running:
            dt = self.clock.tick(FPS) / 1000
            self.handle_events(dt)
            self.render(dt)
        pygame.quit()

    def handle_events(self, dt):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
        keys=pygame.key.get_pressed()
        update(keys, self.world, dt)

    def render(self, dt):
        render(self.world, dt, self.screen)
        pygame.display.flip()


if __name__ == '__main__':
    game = Game()
    game.run()

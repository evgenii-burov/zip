from config import *
import pygame

class Map:
    def __init__(self):
        self.width = SCREEN_WIDTH
        self.height = SCREEN_HEIGHT
        self.border_left = 0
        self.border_right = self.width
        self.border_up = 0
        self.border_down = self.height

        self.color = MAP_COLOR
        self.line_color = LINE_COLOR
        self.line_width = LINE_WIDTH
        self.grid_size = GRID_SIZE

        self.walls = []


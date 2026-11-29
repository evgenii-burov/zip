from config import *
import pygame
import math
from world.map import Map
from world.world import World
from entities.player import Player
from .player_updater import update_player

def update(keys, world, dt):
    update_player(keys, world, dt)

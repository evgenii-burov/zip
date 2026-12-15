from states.game_over_state import GameOverState

from .base_state import State
from world_updater.player_updater import update_player
from world_updater.projectile_updater import update_projectiles
from world_updater.enemy_updater import update_enemies
from renderer.enemy_renderer import render_enemies
from renderer.map_renderer import render_map
from renderer.player_renderer import render_player
from renderer.projectile_renderer import render_projectiles
from world.hud import *

class CombatState(State):
    def __init__(self, state_manager):
        super().__init__(state_manager)

    def enter(self):
        print("Entering Combat State")

    def exit(self):
        print("Exiting Combat State")

    def handle_event(self, event):
        pass  # Handle combat-specific events here

    def update(self, keys, world, dt):
        update_player(keys, world, dt)
        world.HUD.update(world.player, dt, None)
        update_projectiles(world, keys, dt)
        update_enemies(world, dt)
        if not world.player.active:
            self.state_manager.switch_state(GameOverState(self.state_manager))
            # Handle game over logic here
    def render(self, world, dt, screen):
        render_map(world.map, dt, screen)
        render_player(world.player, dt, screen)
        render_enemies(world.enemies, dt, screen)
        render_projectiles(world, dt, screen)
        world.HUD.draw(screen, world.player)
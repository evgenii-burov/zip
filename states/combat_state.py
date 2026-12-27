from .base_state import State
from world_updater.player_updater import update_player
from world_updater.projectile_updater import update_projectiles
from world_updater.enemy_updater import update_enemies
from renderer.enemy_renderer import render_enemies
from renderer.map_renderer import render_map
from renderer.player_renderer import render_player
from renderer.projectile_renderer import render_projectiles
from world.hud import *
from renderer.camera import get_camera_offset

class CombatState(State):
    def __init__(self, state_manager):
        super().__init__(state_manager)

    def enter(self, reset_world=False):
        if reset_world:
            self.world.__init__()  # Reset only when starting or restarting a run
        
    def exit(self):
        pass

    def handle_keys(self, keys, dt):
        pass  # Handle combat-specific keys here

    def check_game_over(self):
        if not self.world.player.active:
            return True
        return False

    def check_victory(self):
        for enemy in self.world.enemies:
            if enemy.active:
                return False
        return True
    
    def update(self, keys, dt):
        update_player(keys, self.world, dt)
        self.world.HUD.update(self.world.player, dt, None)
        update_projectiles(self.world, keys, dt)
        update_enemies(self.world, dt)
        if self.check_game_over():
            self.state_manager.game_over()
        else:
            if self.check_victory():
                self.state_manager.victory()

    def render(self, dt, screen):
        camera_offset = get_camera_offset(self.world, screen)
        render_map(self.world.map, dt, screen, camera_offset)
        render_player(self.world.player, dt, screen, camera_offset)
        render_enemies(self.world.enemies, dt, screen, camera_offset)
        render_projectiles(self.world, dt, screen, camera_offset)
        self.world.HUD.draw(screen, self.world.player)

from .base_state import State
from world_updater.updater import update
from renderer.enemy_renderer import render_enemies
from renderer.map_renderer import render_map
from renderer.player_renderer import render_player
from renderer.projectile_renderer import render_projectiles
from world.hud import *
from renderer.camera import get_camera_offset
from renderer.laser_renderer import render_enemy_lasers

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
        update(keys, self.world, dt)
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
        render_enemy_lasers(self.world.enemies, self.world.map, screen, camera_offset)
        render_projectiles(self.world, dt, screen, camera_offset)
        self.world.HUD.draw(screen, self.world.player)

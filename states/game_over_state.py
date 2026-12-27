from renderer.enemy_renderer import render_enemies
from renderer.map_renderer import render_map
from renderer.player_renderer import render_player
from renderer.projectile_renderer import render_projectiles
from world.hud import *
from .base_state import State
from renderer.camera import get_camera_offset
from renderer.laser_renderer import render_enemy_lasers


class GameOverState(State):
    def __init__(self, state_manager):
        super().__init__(state_manager)

    def enter(self):
        self.world.HUD.message_title = "Game Over"
        self.world.HUD.message_hint = "Press R to Restart or ESC to Quit"

    def exit(self):
        self.world.HUD.message_title = None
        self.world.HUD.message_hint = None

    def handle_keys(self, keys, dt):
        if keys[pygame.K_r]:
            self.state_manager.start_combat()

    def update(self, keys, dt):
        self.world.HUD.update(self.world.player, dt, None)

    def render(self, dt, screen):
        camera_offset = get_camera_offset(self.world, screen)
        render_map(self.world.map, dt, screen, camera_offset)
        render_enemies(self.world.enemies, dt, screen, camera_offset)
        render_enemy_lasers(self.world.enemies, self.world.map, screen, camera_offset)
        render_projectiles(self.world, dt, screen, camera_offset)
        self.world.HUD.draw(screen, self.world.player)

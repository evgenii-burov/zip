from .base_state import State


class PauseState(State):
    def enter(self):
        self.world.HUD.set_message("Paused", "Press P to Resume")

    def exit(self):
        self.world.HUD.clear_message()

    def handle_keys(self, keys, dt):
        pass

    def update(self, keys, dt):
        # Keep the paused game visible without advancing gameplay.
        pass

    def render(self, dt, screen):
        self.state_manager.combat_state.render(dt, screen)

from states.combat_state import CombatState
from states.game_over_state import GameOverState
from states.victory_state import VictoryState
from states.pause_state import PauseState

class StateManager:
    def __init__(self, world):
        self.world = world
        self.combat_state = CombatState(self)
        self.game_over_state = GameOverState(self)
        self.victory_state = VictoryState(self)
        self.pause_state = PauseState(self)
        self.current_state = self.combat_state
        self.current_state.enter(reset_world=True)

    def _switch_state(self, new_state):
        if self.current_state:
            self.current_state.exit()
        self.current_state = new_state
        self.current_state.enter()

    def start_combat(self):
        if self.current_state:
            self.current_state.exit()
        self.current_state = self.combat_state
        self.current_state.enter(reset_world=True)

    def game_over(self):
        self._switch_state(self.game_over_state)

    def victory(self):
        self._switch_state(self.victory_state)

    def pause(self):
        if self.current_state == self.combat_state:
            self._switch_state(self.pause_state)
        elif self.current_state == self.pause_state:
            self._switch_state(self.combat_state)

    def handle_keys(self, keys, dt):
        if self.current_state:
            self.current_state.handle_keys(keys, dt)

    def update(self, keys, dt):
        if self.current_state:
            self.current_state.update(keys, dt)

    def render(self, dt, screen):
        if self.current_state:
            self.current_state.render(dt, screen)

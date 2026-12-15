class StateManager:
    def __init__(self):
        self.states = []
        self.current_state = None

    def switch_state(self, new_state):
        if self.current_state:
            self.current_state.exit()
        self.current_state = new_state
        self.current_state.enter()

    # def handle_event(self, event):
    #     if self.current_state:
    #         self.current_state.handle_event(event)

    def update(self, keys, world, dt):
        if self.current_state:
            self.current_state.update(keys, world, dt)

    def render(self, world, dt, screen):
        if self.current_state:
            self.current_state.render(world, dt, screen)

class State:
    def __init__(self, state_manager):
        self.state_manager = state_manager

    def enter(self):
        pass

    def exit(self):
        pass

    # def handle_event(self, event):
    #     pass

    def update(self, keys, world, dt):
        pass

    def render(self, world, dt, screen):
        pass
class State:
    def __init__(self, state_manager):
        self.state_manager = state_manager
        self.world = self.state_manager.world

    def enter(self):
        pass

    def exit(self):
        pass

    # def handle_event(self, event):
    #     pass

    def update(self, keys, dt):
        pass

    def render(self, dt, screen):
        pass
class Entity:
    def __init__(self, pos0, radius, velocity, color):
        self.position = pos0
        self.radius = radius
        self.velocity = velocity
        self.color = color

    def update(self, dt):
        pass

    def render(self, dt):
        pass
class Entity:
    def __init__(self, pos0, radius, velocity, color, hp):
        self.position = pos0
        self.radius = radius
        self.velocity = velocity
        self.color = color
        self.hp = hp

    @property
    def active(self):
        return self.hp > 0

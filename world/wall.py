from config import GRID_SIZE


class Wall:
    def __init__(self, top_left0, outside=False):
        self.outside = outside
        self.top_left = top_left0
        self.size = (GRID_SIZE, GRID_SIZE)

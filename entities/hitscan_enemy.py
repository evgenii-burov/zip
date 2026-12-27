from config import ENEMY_LASER_INITIAL_DELAY
from .enemy import Enemy, random_attack_delay


class HitscanEnemy(Enemy):
    def __init__(self, pos0, **kwargs):
        super().__init__(pos0, **kwargs)
        self.laser_phase = "cooldown"
        self.laser_phase_timer = random_attack_delay(ENEMY_LASER_INITIAL_DELAY)
        self.laser_direction = (1.0, 0.0)
        self.laser_target_position = pos0

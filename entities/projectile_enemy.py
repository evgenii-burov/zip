from config import ENEMY_PROJECTILE_INITIAL_DELAY
from .enemy import Enemy, random_attack_delay


class ProjectileEnemy(Enemy):
    """Enemy archetype that tracks a predicted aim point and fires projectiles."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fire_cd = random_attack_delay(ENEMY_PROJECTILE_INITIAL_DELAY)

from .player_updater import update_player
from .enemy_updater import update_enemies
from .weapon_updater import update_weapons
from .projectile_updater import update_projectiles

def update(keys, world, dt):
    update_player(keys, world, dt)
    update_weapons(world, keys, dt)
    update_enemies(world, dt)
    update_projectiles(world, dt)
    world.HUD.update(world.player, dt, None)

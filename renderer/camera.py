def get_camera_offset(world, surface):
    view_width, view_height = surface.get_size()
    map = world.map
    player_x, player_y = world.player.position

    camera_x = player_x - view_width / 2
    camera_y = player_y - view_height / 2
    camera_x = max(0, min(camera_x, max(0, map.width - view_width)))
    camera_y = max(0, min(camera_y, max(0, map.height - view_height)))
    return camera_x, camera_y

from config import *


def update_hud(world, dt):
    """Обновляет все элементы худа."""
    _update_fps(world, dt)
    _update_blink_cd(world, dt)


def _update_fps(world, dt):
    """Обновляет FPS-сообщение в левом верхнем углу."""
    frametime = dt*1000
    world.hud.fps = frametime

    text = f"Frametime: {world.hud.fps}"
    _set_message(world.hud, "fps", text,
                 (TOP_LEFT_MSG_POS_X, TOP_LEFT_MSG_POS_Y),
                 TOP_LEFT_MSG_SIZE, TOP_LEFT_MSG_COLOR)


def _update_blink_cd(world, dt):
    """Обновляет сообщение с blink_cd по центру экрана."""
    blink_cd = world.player.blink_cd
    world.hud.blink_cd = blink_cd

    text = f"Blink cooldown: {blink_cd:.2f}"
    pos = (0, SCREEN_CENTER[1] + SCREEN_HEIGHT//2 - 50)
    _set_message(world.hud, "blink_cd", text, pos,
                 TOP_LEFT_MSG_SIZE, TOP_LEFT_MSG_COLOR)


def _screen_center(world):
    w, h = world.screen.get_size() if hasattr(world, "screen") else (800, 600)
    return (w // 2, h // 2)


def _set_message(hud, key, text, pos, size, color):
    """Обновляет или добавляет сообщение с заданным ключом."""
    for msg in hud.messages:
        if msg.get("key") == key:
            msg["text"] = text
            msg["pos"] = pos
            msg["size"] = size
            msg["color"] = color
            return
    hud.messages.append({
        "key": key,
        "text": text,
        "pos": pos,
        "size": size,
        "color": color,
        "ttl": None,
    })
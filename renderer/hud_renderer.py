import pygame

from config import TEXT_SPACING


def render_hud(world, dt, surface):
    """Отрисовывает все сообщения худа на surface."""
    for msg in world.hud.messages:
        _render_text(surface, msg)


def _render_text(surface, msg):
    font = pygame.font.Font(None, max(8, msg["size"] * 2))
    # Разбиваем по строкам (на случай многострочных сообщений)
    lines = msg["text"].split("\n")
    x, y = msg["pos"]
    for i, line in enumerate(lines):
        rendered = font.render(line, True, msg["color"])
        surface.blit(rendered, (x, y + i * (msg["size"] + TEXT_SPACING)))
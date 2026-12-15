import pygame

from config import *

class HUD:

    def __init__(self, screen_size):

        self.screen_width, self.screen_height = screen_size

        self.fps = 0
        self.fps_update_time = 0

        self.message_title = None
        self.message_hint = None

        self.font_fps = pygame.font.Font(
            None,
            HUD_FPS_FONT_SIZE
        )

        self.font_title = pygame.font.Font(
            None,
            HUD_MESSAGE_TITLE_SIZE
        )

        self.font_hint = pygame.font.Font(
            None,
            HUD_MESSAGE_HINT_SIZE
        )

        # Поверхности для полноэкранного затемнения
        self.overlay = pygame.Surface(
            screen_size,
            pygame.SRCALPHA
        )

        self.overlay.fill(HUD_OVERLAY_COLOR)

        # Центральная панель
        self.message_panel = pygame.Surface(
            (HUD_MESSAGE_PANEL_WIDTH, HUD_MESSAGE_PANEL_HEIGHT),
            pygame.SRCALPHA
        )

        self.message_panel.fill(HUD_MESSAGE_BACKGROUND_COLOR)

        pygame.draw.rect(
            self.message_panel,
            HUD_MESSAGE_OUTLINE_COLOR,
            self.message_panel.get_rect(),
            HUD_MESSAGE_OUTLINE_WIDTH
        )

    # =========================
    # UPDATE
    # =========================

    def update(self, player, dt, clock):

        # FPS
        if self.fps_update_time == 0:
            self.fps_update_time = 0
            self.fps = round(1/dt if dt > 0 else 0, 0)
            self.fps_update_time = HUD_FPS_UPDATE_INTERVAL
        else:
            self.fps_update_time = max(self.fps_update_time - dt, 0)

        # Здесь при необходимости можно обновлять
        # дополнительные элементы HUD.

    def set_message(self, title, hint):

        self.message_title = title
        self.message_hint = hint

    def clear_message(self):

        self.message_title = None
        self.message_hint = None

    # =========================
    # DRAW
    # =========================

    def draw(self, surface, player):

        self.draw_fps(surface)
        self.draw_health(surface, player)

        if self.message_title is not None:
            self.draw_message(surface)

    # =========================
    # FPS
    # =========================

    def draw_fps(self, surface):

        text = self.font_fps.render(
            f"FPS: {self.fps}",
            True,
            HUD_FPS_COLOR
        )

        surface.blit(text, HUD_FPS_POSITION)

    # =========================
    # HEALTH BAR
    # =========================

    def draw_health(self, surface, player):

        x = HUD_HEALTH_MARGIN
        y = self.screen_height - HUD_HEALTH_HEIGHT - HUD_HEALTH_MARGIN

        rect = pygame.Rect(
            x,
            y,
            HUD_HEALTH_WIDTH,
            HUD_HEALTH_HEIGHT
        )

        # Фон полоски
        pygame.draw.rect(
            surface,
            HUD_HEALTH_BACKGROUND_COLOR,
            rect
        )

        # Заполнение
        health_ratio = max(
            0.0,
            min(1.0, player.hp / PLAYER_HP)
        )

        fill_width = int(HUD_HEALTH_WIDTH * health_ratio)

        if fill_width > 0:
            pygame.draw.rect(
                surface,
                HUD_HEALTH_COLOR,
                (x, y, fill_width, HUD_HEALTH_HEIGHT)
            )

        # Контур
        pygame.draw.rect(
            surface,
            HUD_HEALTH_OUTLINE_COLOR,
            rect,
            2
        )

    # =========================
    # SCREEN MESSAGE
    # =========================

    def draw_message(self, surface):

        # Полноэкранное затемнение
        surface.blit(self.overlay, (0, 0))

        # Центральная панель
        panel_rect = self.message_panel.get_rect(
            center=(
                self.screen_width // 2,
                self.screen_height // 2
            )
        )

        surface.blit(
            self.message_panel,
            panel_rect
        )

        # Заголовок
        title = self.font_title.render(
            self.message_title,
            True,
            HUD_MESSAGE_TITLE_COLOR
        )

        title_rect = title.get_rect(
            center=(
                self.screen_width // 2,
                self.screen_height // 2 + HUD_MESSAGE_TITLE_Y_OFFSET
            )
        )

        surface.blit(title, title_rect)

        # Подсказка
        if self.message_hint:

            hint = self.font_hint.render(
                self.message_hint,
                True,
                HUD_MESSAGE_HINT_COLOR
            )

            hint_rect = hint.get_rect(
                center=(
                    self.screen_width // 2,
                    self.screen_height // 2 + HUD_MESSAGE_HINT_Y_OFFSET
                )
            )

            surface.blit(hint, hint_rect)

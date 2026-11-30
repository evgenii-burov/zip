class HUD:
    """Хранилище сообщений и данных для отрисовки худа."""
    def __init__(self):
        # Список сообщений, которые надо отрисовать.
        # Каждое сообщение — dict:
        #   {"text": str, "pos": (x, y), "size": int, "color": (r, g, b)}
        self.messages = []

        # Данные, обновляемые в hud_updater
        self.fps = 0
        self.blink_cd = 0.0

    def add_message(self, text, pos, size, color, ttl=None):
        """Добавить сообщение. ttl — время жизни в секундах (None = навсегда)."""
        self.messages.append({
            "text": text,
            "pos": pos,
            "size": size,
            "color": color,
            "ttl": ttl,
        })

    def clear(self):
        self.messages.clear()
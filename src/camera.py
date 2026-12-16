from settings import *

class Camera:
    def __init__(self):
        self.x = 0.0
        self.smoothness = 0.1

    def update(self, player):
        target_x = player.rect.centerx - WIDTH // 2

        self.x += (target_x - self.x) * self.smoothness

        self.x = max(
            0,
            min(self.x, WORLD_WIDTH - WIDTH)
        )

    def apply(self, rect):
        return rect.move(-int(self.x), 0)

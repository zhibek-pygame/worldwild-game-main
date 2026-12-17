class Missions:
    def __init__(self):
        self.total = 3
        self.found = 0
        self.score = 0

        self.completed = False

    def discover(self, animal):
        if not animal.discovered:
            animal.discovered = True
            self.found += 1
            self.score += 100

            if self.found >= self.total:
                self.completed = True

    def draw(self, screen, font):
        text = font.render(
            f"Animals discovered: {self.found}/{self.total}",
            True,
            (255, 255, 255)
        )

        score = font.render(
            f"Score: {self.score}",
            True,
            (255, 220, 80)
        )

        screen.blit(text, (25, 25))
        screen.blit(score, (25, 65)) 
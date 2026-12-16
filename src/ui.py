import pygame

class UI:
    def __init__(self):
        self.font = pygame.font.SysFont("Arial", 24, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 18)

    def draw(self, screen, missions, hp, high_score):
        panel = pygame.Surface((470, 155), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 165))
        screen.blit(panel, (10, 10))

        missions.draw(screen, self.font)

        # Отображение здоровья (HP) и лучшего рекорда
        hp_color = (120, 255, 120) if hp > 1 else (255, 90, 90)
        hp_txt = self.font.render(f"HP (Жизни): {hp}/3", True, hp_color)
        hs_txt = self.small_font.render(f"Рекорд: {high_score}", True, (200, 220, 255))

        screen.blit(hp_txt, (25, 100))
        screen.blit(hs_txt, (270, 104))

        controls = self.small_font.render(
            "A/D - Ходить | SPACE - Прыжок | E - Изучить",
            True,
            (255, 255, 255)
        )
        screen.blit(controls, (25, 132))

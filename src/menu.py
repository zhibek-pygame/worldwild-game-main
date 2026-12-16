import pygame
import os

from main import BASE_DIR

pygame.init()

WIDTH = 1200
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wild World")

menu_background = pygame.image.load(
    os.path.join(BASE_DIR, "assets", "menu", "background.png")
).convert()

menu_background = pygame.transform.scale(
    menu_background, (WIDTH, HEIGHT)
)

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(menu_background, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
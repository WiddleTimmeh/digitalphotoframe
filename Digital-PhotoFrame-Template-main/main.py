import random
import time
from pathlib import Path

import pygame


WIDTH = 600
HEIGHT = 300

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Digital Photo Frame")

image_directory = Path(__file__).resolve().parent
images = [
    pygame.image.load(str(image_directory / f"image{number}.jpg")).convert()
    for number in range(1, 6)
]

image = random.choice(images)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            image = random.choice(images)

    if running:
        screen.blit(image, (0, 0))
        pygame.display.update()
        time.sleep(0.01)

pygame.quit()

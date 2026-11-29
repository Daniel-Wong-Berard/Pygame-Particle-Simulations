import pygame
from config import *
from sys import exit

pygame.init()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(str(FPS))
clock = pygame.time.Clock()

run = True

while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            exit()


    pygame.display.update()
    clock.tick(FPS)
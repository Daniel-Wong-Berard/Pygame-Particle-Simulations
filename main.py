import pygame
from config import *
from particle import *
from sys import exit

pygame.init()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(str(FPS))
clock = pygame.time.Clock()

test_particle = Particle(1,0,0,WINDOW_WIDTH/2, WINDOW_HEIGHT/2, 25, 'white')

run = True
while run:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            exit()

    window.fill('black')
    test_particle.draw(window)
    pygame.display.update()
    clock.tick(FPS)
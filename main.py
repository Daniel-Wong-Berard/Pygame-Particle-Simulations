import pygame
from config import *
from particle import *
from sys import exit

pygame.init()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(str(FPS))
clock = pygame.time.Clock()

test_particle = Particle(1,10,15,WINDOW_WIDTH/2, WINDOW_HEIGHT/2, 25, 'white')
particles = [test_particle]

def draw_all():
    window.fill('black')
    for particle in particles:
        particle.draw(window)

run = True
while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            exit()

    for particle in particles:
        particle.update_all()
    
    draw_all()
    pygame.display.update()
    clock.tick(FPS)
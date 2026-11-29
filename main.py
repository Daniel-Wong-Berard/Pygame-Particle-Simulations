import pygame
from config import *
from particle import *
from sys import exit

pygame.init()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(str(FPS))
clock = pygame.time.Clock()

test_particle = Particle(1,Vector(10,10),Vector(WINDOW_WIDTH/2, WINDOW_HEIGHT/2), 25, 'white')
test_particle2 = Particle(2,Vector(-15,-15),Vector(200, 200), 50, 'white')
particles = [test_particle, test_particle2]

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
        for particle2 in particles:
            if particle != particle2 and detect_collision(particle, particle2):
                particle.vel, particle2.vel = resolve_collision(particle, particle2)

        particle.update_all()

    draw_all()
    pygame.display.update()
    clock.tick(FPS)
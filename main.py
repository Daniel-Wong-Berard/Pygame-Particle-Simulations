import pygame
from config import *
from particle import *
from sys import exit
from grid import Spacial_Grid, Cell
from environment import *

pygame.init()

window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption(str(FPS))
clock = pygame.time.Clock()

test_particle = Particle(1,Vector(1000,1000),Vector(WINDOW_WIDTH/2, WINDOW_HEIGHT/2), 25, 'white')
test_particle2 = Particle(2,Vector(-400,-400),Vector(200, 200), 50, 'white')
particles = [test_particle, test_particle2]

grid = Spacial_Grid(WINDOW_WIDTH, WINDOW_HEIGHT, 100)
hopper = Hopper(50, 45)
hopper.set_walls()

def draw_all():
    window.fill('black')
    for particle in particles:
        particle.draw(window)
    hopper.draw(window)
    
    
run = True
while run:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
            exit()

    grid.clear()
    hopper.clicked()
    for particle in particles:
        grid.add_particle(particle)
    for particle in particles:
        nearby_particles = grid.get_nearby_particles(particle)
        for other_particle in nearby_particles:
            if particle != other_particle:
                handle_collision(particle, other_particle)

    for particle in particles:
        particle.update_all()

    draw_all()
    pygame.display.update()
    clock.tick(FPS) 
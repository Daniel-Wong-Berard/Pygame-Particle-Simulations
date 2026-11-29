import pygame
from config import *

class Particle:
    def __init__(self, mass, x_vel, y_vel, x_pos, y_pos, radius, colour,):
        self.mass = mass
        self.x_vel = x_vel
        self.y_vel = y_vel
        self.radius = radius
        self.colour = colour
        self.x_pos = x_pos
        self.y_pos = y_pos

    def draw(self,window):
        pygame.draw.circle(window,self.colour, (self.x_pos, self.y_pos), self.radius)
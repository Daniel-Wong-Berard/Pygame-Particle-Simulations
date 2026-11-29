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

    def update(self):
        self.x_pos += self.x_vel
        self.y_pos += self.y_vel

    def border_collisions(self):
        # if the particle collides with a wall, its velocity in that direction is reversed
        if self.x_pos - self.radius < 0:
            self.x_pos = 0 + self.radius
            self.x_vel = self.x_vel * -1
        if self.x_pos + self.radius > WINDOW_WIDTH:
            self.x_pos = WINDOW_WIDTH - self.radius
            self.x_vel = self.x_vel * -1
        if self.y_pos - self.radius < 0:
            self.y_pos = 0 + self.radius
            self.y_vel = self.y_vel * -1
        if self.y_pos + self.radius > WINDOW_HEIGHT:
            self.y_pos = WINDOW_HEIGHT - self.radius
            self.y_vel = self.y_vel * -1

    def update_all(self):
        self.update()
        self.border_collisions()
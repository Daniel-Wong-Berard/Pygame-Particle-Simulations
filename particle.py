import pygame
from config import *
from vector import Vector

class Particle:
    def __init__(self, mass, vel: Vector, pos: Vector, radius, colour,):
        self.mass = mass
        self.vel = vel
        self.pos = pos
        self.radius = radius
        self.colour = colour

    def draw(self,window):
        pygame.draw.circle(window,self.colour, (self.pos.x, self.pos.y), self.radius)

    def update(self):
        self.pos = self.pos.add(self.vel)

    def border_collisions(self):
        # if the particle collides with a wall, its velocity in that direction is reversed
        if self.pos.x - self.radius < 0:
            self.pos.x = 0 + self.radius
            self.vel.x = self.vel.x * -1
        if self.pos.x + self.radius > WINDOW_WIDTH:
            self.pos.x = WINDOW_WIDTH - self.radius
            self.vel.x = self.vel.x * -1
        if self.pos.y - self.radius < 0:
            self.pos.y = 0 + self.radius
            self.vel.y = self.vel.y * -1
        if self.pos.y + self.radius > WINDOW_HEIGHT:
            self.pos.y = WINDOW_HEIGHT - self.radius
            self.vel.y = self.vel.y * -1

    def update_all(self):
        self.update()
        self.border_collisions()

#detects if two particles are colliding
def detect_collision(particle1: Particle, particle2: Particle):
    sum_radii = (particle1.radius + particle2.radius)**2
    distance_centers = particle1.pos.subtract(particle2.pos).magnitude()**2
    
    if distance_centers < sum_radii:
        return True
    else: 
        return False

def resolve_collision(particle1: Particle, particle2: Particle):
    distance_vector = particle2.pos.subtract(particle1.pos)
    delta_velocity = particle2.vel.subtract(particle1.vel)

    dist_sq = distance_vector.magnitude_squared().x + distance_vector.magnitude_squared().y
    dot = delta_velocity.dot(distance_vector)
    mass_sum = particle1.mass + particle2.mass

    particle1.vel.x = particle1.vel.x + (2 * particle2.mass / mass_sum) * (dot / dist_sq) * distance_vector.x
    particle1.vel.y = particle1.vel.y + (2 * particle2.mass / mass_sum) * (dot / dist_sq) * distance_vector.y

    particle2.vel.x = particle2.vel.x - (2 * particle1.mass / mass_sum) * (dot / dist_sq) * distance_vector.x
    particle2.vel.y = particle2.vel.y - (2 * particle1.mass / mass_sum) * (dot / dist_sq) * distance_vector.y

    return Vector(particle1.vel.x, particle1.vel.y), Vector(particle2.vel.x, particle2.vel.y)
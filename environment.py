import pygame
from vector import Vector
import math
from config import *

class Line:
    def __init__(self, start: Vector, end: Vector, width, colour):
        self.start = start
        self.end = end
        self.width = width
        self.colour = colour

    def draw(self, window):
        pygame.draw.line(window, self.colour, (self.start.x, self.start.y), (self.end.x, self.end.y), self.width)

class Hopper:
    def __init__(self, width, angle):
        self.width = width
        self.angle = angle
        self.left_wall = None
        self.right_wall = None

    def set_walls(self):
        left_wall_start = Vector(WINDOW_WIDTH/2 - self.width/2, HOPPER_START_HEIGHT)
        left_wall_end = Vector(0, HOPPER_START_HEIGHT - math.tan(math.radians(self.angle)) * left_wall_start.x)

        right_wall_start = Vector(WINDOW_WIDTH/2 + self.width/2, HOPPER_START_HEIGHT)
        right_wall_end = Vector(WINDOW_WIDTH, HOPPER_START_HEIGHT - math.tan(math.radians(self.angle)) * (WINDOW_WIDTH - right_wall_start.x))

        self.left_wall = Line(left_wall_start, left_wall_end, 4, 'white')
        self.right_wall = Line(right_wall_start, right_wall_end, 4, 'white')

    def draw(self, window):
        self.left_wall.draw(window)
        self.right_wall.draw(window)

    def clicked(self):
        if pygame.mouse.get_pressed()[0]:
            mouse_pos = pygame.mouse.get_pos()
            mouse_pos = Vector(mouse_pos[0], mouse_pos[1])
            if HOPPER_START_HEIGHT - abs(mouse_pos.y) < 10:
                if mouse_pos.x < WINDOW_WIDTH/2:
                    self.right_wall.start.x = self.right_wall.start.x + self.left_wall.start.x - mouse_pos.x
                    self.left_wall.start.x = mouse_pos.x
                else:
                    self.left_wall.start.x = self.left_wall.start.x + self.right_wall.start.x - mouse_pos.x
                    self.right_wall.start.x = mouse_pos.x

                if abs(self.left_wall.start.x - self.right_wall.start.x) < HOPPER_MINIMUM_WIDTH:
                    self.left_wall.start.x = WINDOW_WIDTH/2 - HOPPER_MINIMUM_WIDTH/2
                    self.right_wall.start.x = WINDOW_WIDTH/2 + HOPPER_MINIMUM_WIDTH/2
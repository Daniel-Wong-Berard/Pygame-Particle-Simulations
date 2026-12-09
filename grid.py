from config import *
from particle import Particle

class Cell:
    def __init__(self,row, column):
        self.particles = []
        self.column = column
        self.row = row

    def add_particle(self, particle):
        self.particles.append(particle)
    def clear(self):
        self.particles.clear()

class Spacial_Grid:
    def __init__(self, width, height, cell_size):
        self.cell_size = cell_size
        self.columns = width // cell_size
        self.rows = height // cell_size

        self.grid = [[Cell(row,column) for row in range(self.rows)] for column in range(self.columns)]

    def get_cell(self, particle):
        column = int(particle.pos.x // self.cell_size)
        row = int(particle.pos.y // self.cell_size)

        return self.grid[column][row]

    def add_particle(self, particle):
        self.get_cell(particle).add_particle(particle)

    def clear(self):
        for row in self.grid:
            for cell in row:
                cell.clear()
    
    def get_nearby_particles(self, particle):
        nearby_particles = []
        cell = self.get_cell(particle)
        for i in range(-1,2):
            for j in range(-1,2):
                if cell.row + i >= 0 and cell.row + i < self.rows and cell.column + j >= 0 and cell.column + j < self.columns:
                    nearby_particles.extend(self.grid[cell.column + j][cell.row + i].particles)
        
        return nearby_particles                     
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def add(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def subtract(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    def multiply(self, num):
        return Vector(self.x * num, self.y * num)
    
    def divide(self, num):
        return Vector(self.x / num, self.y / num)

    def magnitude_squared(self):
        return Vector(self.x ** 2, self.y ** 2)

    def magnitude(self):
        return (self.magnitude_squared().x + self.magnitude_squared().y) ** 0.5

    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            return Vector(0, 0)
        return self.divide(mag)

    def dot(self, other):
        return self.x * other.x + self.y * other.y
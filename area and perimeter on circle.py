import math
from fractions import Fraction

fraction1 = Fraction(22,7)
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return fraction1 * (self.radius ** 2)

    def perimeter(self):
        return 2 * fraction1 * self.radius
    
r = float(input("Enter the radius of the circle: "))
c = Circle(r)

print("Area of the circle:", c.area())
print("Perimeter of the circle:", c.perimeter())

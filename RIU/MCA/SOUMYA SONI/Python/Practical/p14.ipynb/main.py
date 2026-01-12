from shapes.circle import Circle, Point
from shapes.rectangle import Rectangle

p = Point(0, 0)
c = Circle(p, 5)
r = Rectangle(4, 6)

print("Circle Area:", c.area())
print("Circle Perimeter:", c.perimeter())
print("Rectangle Area:", r.area())
print("Rectangle Perimeter:", r.perimeter())

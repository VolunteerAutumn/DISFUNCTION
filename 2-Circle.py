class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14 * self.radius

    def __eq__(self, other):
        return self.radius == other.radius

    def __lt__(self, other):
        return self.circumference() < other.circumference()
    def __gt__(self, other):
        return self.circumference() > other.circumference()
    def __le__(self, other):
        return self.circumference() <= other.circumference()
    def __ge__(self, other):
        return self.circumference() >= other.circumference()

    def __add__(self, value):
        return Circle(self.radius + value)
    def __sub__(self, value):
        return Circle(self.radius - value)
    def __iadd__(self, value):
        self.radius += value
        return self
    def __isub__(self, value):
        self.radius -= value
        return self

    def __str__(self):
        return f"Circle(radius={self.radius})"


if __name__ == "__main__":
    c1 = Circle(3)
    c2 = Circle(5)
    c3 = Circle(3)

    print(c1 == c3)   # True  (equal radii)
    print(c1 == c2)   # False
    print(c1 < c2)    # True  (smaller circumference)
    print(c1 > c2)    # False
    print(c1 <= c3)   # True
    print(c1 >= c2)   # False

    c4 = c1 + 2       # new Circle, radius 5
    print(c4)         # Circle(radius=5)

    c5 = c2 - 1       # new Circle, radius 4
    print(c5)         # Circle(radius=4)

    c1 += 4           # in-place, radius becomes 7
    print(c1)         # Circle(radius=7)

    c1 -= 2           # in-place, radius becomes 5
    print(c1)         # Circle(radius=5)

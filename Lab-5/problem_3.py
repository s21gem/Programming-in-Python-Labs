# Lab 05 - Problem 3: Shape, Rectangle and Circle
# Topics: Inheritance, Method Overriding, Polymorphism

import math


class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        """Every shape must work out its own area."""
        raise NotImplementedError("Subclasses must implement area()")


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


if __name__ == "__main__":
    shapes = [Rectangle(5, 3), Circle(4), Rectangle(2.5, 10), Circle(1)]

    # Polymorphism: the same call, area(), runs a different method for each class.
    for shape in shapes:
        if isinstance(shape, Rectangle):
            details = f"width={shape.width}, height={shape.height}"
        else:
            details = f"radius={shape.radius}"
        print(f"{shape.name:<10} ({details:<22}) area = {shape.area():.2f}")

    print("\nCalling area() on the plain Shape class:")
    try:
        Shape("Unknown").area()
    except NotImplementedError as error:
        print("Error:", error)

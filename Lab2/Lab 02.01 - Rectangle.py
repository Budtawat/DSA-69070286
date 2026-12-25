"""Rectangle class"""

class Rectangle:
    def __init__(self, h, w):
        self.height = h
        self.width = w

    def calculate_area(self):
        return self.height * self.width

    def calculate_perimeter(self):
        return 2 * (self.height + self.width)


rectangle = Rectangle(float(input()), float(input()))

condition = input()
if condition == "area":
    result = rectangle.calculate_area()
else:
    result = rectangle.calculate_perimeter()

print(f"{result:.2f}")

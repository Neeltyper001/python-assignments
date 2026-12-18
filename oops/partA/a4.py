import math

class Shape:

    def __init__(self, *dimension):
        self.dimension = dimension


    def describe(self):
        return f"{type(self).__name__}"


class Circle(Shape):

    def __init__(self, radius):
        super().__init__(radius)

    def perimeter(self):
        return self.dimension[0] * 2 * math.pi

    def area(self):
        return math.pi * self.dimension[0] ** 2

class Rectangle(Shape):
    def __init__(self, length, breadth):
        super().__init__(length, breadth)

        
    def perimter(self):
        return 2 * (self.dimension[0] + self.dimension[1])

    def area(self):
        return self.dimension[0] * self.dimension[1]

class Triangle(Shape):
    def __init__(self, side, base, height):
        super().__init__(side,base,height)
        
    def perimeter(self):
        return 3*self.dimension[0]

    def area(self):
        return 1/2 * self.dimension[1] * self.dimension[2]


if __name__ == "__main__":
    shapes = [Circle(2) , Rectangle(4,5) , Triangle(3,4,5)]

    for each_shape in shapes:
        print(f"{each_shape.describe()} {round(each_shape.area(),2)}")

    print(f"Total area: ",round(sum(each_shape.area() for each_shape in shapes),2))
    print("Largest : ",type(max(shapes, key=lambda shape: shape.area())).__name__)
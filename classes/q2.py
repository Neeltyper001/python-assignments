class Rectangle:

    def __init__(self,length,width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2*(self.length + self.width)

    def is_square(self):
        return self.length == self.width

    def scale(self , factor):
        return (self.length * factor, self.width *factor)

if __name__ == "__main__":    
    rectangle_1 = Rectangle(4,5)
    rectangle_2 = Rectangle(2,2)
    rectangle_3 = Rectangle(3,5)

    print(rectangle_1.perimeter(), rectangle_1.area(), rectangle_1.is_square(), rectangle_1.scale(3))

    rectangles = list([rectangle_1, rectangle_2, rectangle_3])

    max_area_rectangle = 0
    for rectangle in rectangles:    
        if rectangle.is_square():
            continue
        else:
            if rectangle.area() > max_area_rectangle:            
                max_area_rectangle = rectangle.area()         

    print(f"The largest area of rectangle is {max_area_rectangle}")

def function_rectangle_area(a, b):
    """Calculate the area of a rectangle."""
    return a * b


def function_triangle_area(h, a):
    """Calculate the area of a triangle."""
    return 0.5 * h * a


def function_circle_area(r):
    """Calculate the area of a circle."""
    import math
    return math.pi * r ** 2

#######3######Головна программа############

your_choice = input("Enter figure (rectangle, triangle, circle): ")

if your_choice == "rectangle":
    a = float(input("Enter length of rectangle: "))
    b = float(input("Enter width of rectangle: "))
    print(f"Area of rectangle: {round(function_rectangle_area(a, b), 2)}")
elif your_choice == "triangle": 
    a = float(input("Enter base of triangle: "))
    h = float(input("Enter height of triangle: "))
    print(f"Area of triangle: {round(function_triangle_area(a, h), 2)}")
elif your_choice == "circle":
    r = float(input("Enter radius of circle: "))
    print(f"Area of circle: {round(function_circle_area(r), 2)}")

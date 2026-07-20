# Inheritance

class Vehicle:
    company = "ABC Motors"

    def __init__(self, n_tyres, model_number, mileage):
        self.n_tyres = n_tyres
        self.model_number = model_number
        self.mileage = mileage


    def vehicle_details(self):
        return f"The vehicle model {self.model_number} has {self.n_tyres} tyres and a mileage of {self.mileage}"
    

v1 = Vehicle(8, "T123", 10)
print(v1.vehicle_details())


class Car(Vehicle):
    pass

# Car is called the child/derived/sub class
# Vehicle is called the parent/base/super class

# c1 = Car() # TypeError: Vehicle.__init__() missing 3 required positional arguments: 'n_tyres', 'model_number', and 'mileage'

"""
When we create an object of the child class and the child class
does not have its own __init__(), then __init__() of the parent
class gets called.

We have initialize the parent class's instance variables
"""

c1 = Car(4, "C111", 20)
print(c1.vehicle_details())

# The child class can have its own __init__() method

class Car(Vehicle):

    def __init__(self, n_airbags, sunroof=False):
        self.n_airbags = n_airbags
        self.sunroof = sunroof


    def car_details(self):
        if self.sunroof:
            return f"This car has {self.n_airbags} airbags and a sunroof"
        else:
            return f"This car has {self.n_airbags} airbags and no sunroof"

c1 = Car(6, True)
# print(c1.mileage) # AttributeError: 'Car' object has no attribute 'mileage'

"""
When the child class has its own __init__(), the child class 
should manually initialize the parent's attributes
"""

class Car(Vehicle):

    def __init__(self, n_tyres, model_number, mileage, n_airbags, sunroof=False):
        self.n_airbags = n_airbags
        self.sunroof = sunroof

        Vehicle.__init__(self, n_tyres, model_number, mileage)


    def car_details(self):
        print(self.vehicle_details())
        if self.sunroof:
            return f"This car has {self.n_airbags} airbags and a sunroof"
        else:
            return f"This car has {self.n_airbags} airbags and no sunroof"

c1 = Car(4, "C222", 20, 6, True)
print(c1.mileage)
# print(c1.vehicle_details())
print(c1.car_details())

"""
WAP to 
a. Create a class Triangle with 3 sides as instance variables (attributes).
b. Define a area() method that calculates the area of the given triangle object.
Formula: √(s(s-a)(s-b)(s-c), where, a,b,c are sides of the triangle and s = (a+b+c)/2
c. Create another class EquilateralTriangle which inherits class Triangle.
Define a initializer that initializes one attribute - side of the equilateral triangle.
d. Initialize the parent class from child class
e. Calculate the area of an object of EquilateralTriangle using the area method 
of class Triangle.
           
NOTE: equilateral triangle is a triangle whose all sides are equal.
"""

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        ar = (s*(s-self.a)*(s-self.b)*(s-self.c)) ** 0.5
        return ar
    

class EquilateralTriangle(Triangle):
    def __init__(self, side):
        self.side = side
        Triangle.__init__(self, side, side, side)

eq1 = EquilateralTriangle(10)
print(f"Area of equilateral triangle with side 10 is {eq1.area()}")

# super()

class Car(Vehicle):

    def __init__(self, n_tyres, model_number, mileage, n_airbags, sunroof=False):
        self.n_airbags = n_airbags
        self.sunroof = sunroof

        super().__init__(n_tyres, model_number, mileage)


    def car_details(self):
        print(self.vehicle_details())
        if self.sunroof:
            return f"This car has {self.n_airbags} airbags and a sunroof"
        else:
            return f"This car has {self.n_airbags} airbags and no sunroof"

c1 = Car(4, "C222", 20, 6, True)
print(c1.car_details())

# Single inheritance
# When a child class has ONLY 1 parent

# Multiple inheritance
# When a child class has more than 1 parent

class Color:
    def __init__(self, color, shade):
        self.color = color
        self.shade = shade

    def color_details(self):
        return f"Color: {self.color}, Shade: {self.shade}"
    
 
# We will inherit both Vehicle and Color in Car class

class Car(Vehicle, Color):

    def __init__(self, n_tyres, model_number, mileage, n_airbags, color, shade, sunroof=False):
        self.n_airbags = n_airbags
        self.sunroof = sunroof

        super().__init__(n_tyres, model_number, mileage)
        # Color.__init__(self, color, shade)
        super(Vehicle, self).__init__(color, shade)


    def car_details(self):
        print(self.vehicle_details())
        print(self.color_details())
        if self.sunroof:
            return f"This car has {self.n_airbags} airbags and a sunroof"
        else:
            return f"This car has {self.n_airbags} airbags and no sunroof"

c1 = Car(4, "C222", 20, 6, "black", "dark", True)
print(c1.car_details())

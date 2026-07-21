"""
Multilevel inheritance

A --> B --> C
"""

class Company:
    company_name = "ABC Corp"


class Department(Company):
    depart_name = "IT"


class Employee(Department):
    def __init__(self, empid, empname):
        self.empid = empid
        self.empname = empname

    def details(self):
        return f"{self.empname} works for {self.depart_name} at {self.company_name}"
    

emp1 = Employee(1001, "John")
print(emp1.details())


"""
Polymorphism
Any entity that looks the same but behave differently
"""

# * operator behaves differently with int and str
print(10 * 2)
print("hi" * 5)

# +
print(10 + 5) # mathematical addition => 15
print('10' + '5') # concatenation => '105'

# How does python know what to do ?



# help(int)

# Operator overloading

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth
    

r1 = Rectangle(6, 4)
print(r1.area())

r2 = Rectangle(10, 7)
print(r2.area())

# print(r1 + r2) # TypeError: unsupported operand type(s) for +: 'Rectangle' and 'Rectangle'

# To make '+' operator work with Rectangle objects, we need to create
# __add__() method inside the Rectangle class
# __str__() is used to print value for an object

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth
    
    def __add__(self, other):
        # l = self.length + other.length
        # b = self.breadth + other.breadth
        # return l, b
        return self.area() + other.area()
    
    def __repr__(self):
        return f"{self.area()}"
    

    def __str__(self):
        return f"{self.length, self.breadth}"
    

r1 = Rectangle(6, 4)
print(r1.area())

r2 = Rectangle(10, 7)
print(r2.area())

print(r1 + r2)

print(r1)

"""
Q. Create a class Square with instance variable 'side' and instance method area() 
that calculates area of the square 
a. Define __str__ method for class Square
Verify its usage.

b. Define a method to the class Square which checks if a square object is less than another
square1 < square2
Returns True if side of square1 is less than the side of square2, else returns False

c. Define a method to the class Square which subtracts the areas of 2 square 
# square1 - square2
Returns the difference of the areas of both squares (absolute value)
"""

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2
    
    def __str__(self):
        return f"{self.side}"

    def __lt__(self, other):
        return self.side < other.side
    
    def __sub__(self, other):
        return abs(self.area() - other.area())
    

sq1 = Square(6)
sq2 = Square(8)

print(f"Printing object sq1: {sq1}")
print(f"Printing object sq2: {sq2}")
print(f"sq1 < sq2: {sq1 < sq2}")
print(f"sq1 - sq2: {sq1 - sq2}")


# Method Overloading

class A:
    def f1(self, x, y):
        return x + y
    
    def f1(self, a, b, c):
        return a + b + c
    
obj = A()
# print(obj.f1(10,20)) # TypeError: A.f1() missing 1 required positional argument: 'c'
print(obj.f1(1,2,3))

# In Python, there is NO method overloading
# The latest method is called always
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




class Student:
    pass

stu1 = Student()
print(type(stu1))

# stu1 is an object of class Student

# help(list)
# help(Student)

# Instance method: method defined inside a class which is bound to the object/instance

class Student:
    def studying(self):
        print("Student studies for 1 hour")
        print(f"self => {self}")

stu1 = Student()
print(f"stu1 => {stu1}")
stu1.studying() # Python calls studying(stu1)

"""
When we call an instance method using the object, Python passes the object as the first argument of that method
"""

# __init__() method or the Initilizer
# It is an instance method
# It is used to create/initialize instance variables


class Student:

    def __init__(self, roll, name, depart):
        print(f"Initializing the object = {self}")
        self.roll = roll
        self.name = name
        self.department = depart

    def studying(self):
        print("Student studies for 1 hour")
        print(f"self => {self}")

    
s1 = Student(101, "John", "CSE")
print(s1.name)

s2 = Student(102, "Jill", "ECE")
print(s2.name)

# Instance variables are different for every object

# class variables

print("\nCLASS VARAIBLES:")
print("====================")
class Student:

    college = "LPU" # class variable

    def __init__(self, roll, name, depart):
        print(f"Initializing the object = {self}")
        self.roll = roll
        self.name = name
        self.department = depart

    def studying(self):
        print("Student studies for 1 hour")
        print(f"self => {self}")

# class variables are shared between the objects
s1 = Student(101, "John", "CSE")
print(f"College of {s1.name}: {s1.college}")

s2 = Student(102, "Jill", "ECE")
print(f" College of {s2.name}: {s2.college}")

print(f"College name using the class: {Student.college}")


"""
Class method
A method defined inside a class which is bound to the class, not the object

By default, all the methods defined inside the class are instance methods
To create a class method, we use 'classmethod' decorator
"""

print("\nCLASS METHOD:")
print("====================")

class Welcome:
    @classmethod
    def greet(cls):
        print("Hello everyone, good morning!")
        print(cls)


w1 = Welcome()
w1.greet()

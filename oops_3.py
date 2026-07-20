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

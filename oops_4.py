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


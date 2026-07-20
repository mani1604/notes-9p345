"""
WAP to create a function drop_minimum that takes variable length arguments (*args). 
The function takes integers and returns a list of these integers after removing the 
minimum value from the arguments. 
Example: drop_minimum(5, -2, 8, 4, -5, 7, 10), output => [5, -2, 8, 4, 7, 10] 
"""

def drop_minimum(*args):
    # args -> tuple
    out = list(args) # out -> list
    minimum = min(out)
    out.remove(minimum)
    return out


def drop_minimum_loop(*args):
    # args -> tuple
    out = list(args) # out -> list
    minimum = out[0]
    for i in out:
        if i < minimum:
            minimum = i
    
    out.remove(minimum)
    return out

def drop_minimum_1(*args):
    # args -> tuple
    out = []
    minimum = min(args)
    for i in args:
        if i != minimum:
            out.append(i)

print(drop_minimum(5, -2, 8, 4, -5, -5, 7, 10))


"""
Create a function employee(**salary) that takes the name as the keyword argument and 
salary as the value. The function returns 2 values: 
a. Average salary 
b. Name of the person with highest salary 
Call the function and stored the returned values in 2 variables. The print the output like 
this: 
Example: employee(john=50000, jill=70000, mark=60000) 
Average salary is 60000 
Jill gets highest salary
"""

def employee(**salary):
    print(salary)
    avg = sum(salary.values()) / len(salary)
    max_salary = max(salary.values())

    for i in salary:
        if salary[i] == max_salary:
            name = i

    print(f"Average salary is {avg}")
    print(f"{name} gets highest salary")
    # return avg, name

employee(john=50000, jill=70000, mark=60000)

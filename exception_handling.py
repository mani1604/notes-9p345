# WAP to take 2 integers from user and divide them

"""
num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))

result = num1 / num2 # ZeroDivisionError: division by zero
print(result)
"""

# To handle errors in Python, we do exception handing using try-except blocks


while True:
    try:
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter another number: "))

        result = num1 / num2
        print(result)
    except BaseException as message:
        print("ERROR!!!")
        print(type(message))
        print(message)
    except ZeroDivisionError:
        print("Denominator cannot be 0!!!")
    except ValueError:
        print("Only integers are allows as input")

    choice = input("Enter any character to exit and 'y' to continue: ")
    if choice != 'y':
        break





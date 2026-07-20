#n = int(input("Enter a number: "))


# Using loop

# factorial = 1

# for i in range(1, n + 1):
#     factorial *= i

# print("Factorial =", factorial)

# Using recursion

def fact(n):
    if n == 1 or n == 0:
        return 1
    
    return n * fact(n-1)

print(fact(5))

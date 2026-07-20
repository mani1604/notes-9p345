"""
Write a program to find the largest & second largest number from a list.
nums = [5, 6, 9, 2, 11, 3, 1]
output: 9
"""

nums = [15, 5, 6, 9, 2, 11, 3, 1]

largest = float('-inf')
second_largest = float('-inf')

for num in nums:
    if num > largest:
        second_largest = largest
        largest = num

    elif largest > num > second_largest:
        second_largest = num

print(f"Largest: {largest}")
print(f"Second Largest: {second_largest}")



"""
Given a list [4, 5, 7, 1, 2, 3, 11], ele = 10
Print the pair which adds up tp ele
"""

nums = [4, 5, 7, 1, 2, 3, 11, 8]
ele = 10

set1 = set()
out = []

for i in nums:
    z = ele - i
    if z in set1:
        out.append((i, z))
    else:
        set1.add(i)

print(out)



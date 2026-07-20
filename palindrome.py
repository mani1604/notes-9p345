


s = input("Enter a string: ")
s = s.lower()
# s = s.replace(" ", "")

s1 = ""  

for char in s:
    if char.isalpha():
        s1 += char

left = 0
right = len(s1) - 1

is_palindrome = True

while left < right:
    if s1[left] != s1[right]:
        is_palindrome = False
        break

    left += 1
    right -= 1

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")
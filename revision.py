student1 = {'name':"John", "age": 20}
print(student1)

student1["age"] = 21
print(student1)

student1.update({'name': "Jill", "marks": 80.5})
print(student1)


s1 = "Python"
print(s1)

# s1[0] = 'p'

print(s1.replace("P", 'p'))
print(s1)

x = 54.67574
print(round(x, 2))


l1 = [5, 3, 2, 6, 7, 8, 9]

for i in l1:
    if i % 2 != 0:
        print(i)


s2 = "Hello there, we are learning Python"

print(s2.find("learning"))
print(s2.find("Java"))


l3 = [56, 76, 43, 96, 67, 44, 84]
print(l3[2:6:1])
print(l3[-6:-2:1])
print(l3[3:7:-1])








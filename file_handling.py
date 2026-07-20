# Creating a file

# fh = open("file1.txt", "xt")
# fh.write("Hello")
# fh.close()

# Overwrite the file
fh = open("file1.txt", "wt")
fh.write("Hello everyone.\nHow are you?")
fh.close()

# Reading a file
fh = open("file1.txt", "rt")
content = fh.read()
fh.close()

print(content)
print(type(content))

# Using 'with'

with open("file1.txt", "rt") as fh:
    data = fh.read()

print(data)

# x = fh.read() # ValueError: I/O operation on closed file.


## JSON

import json

d1 = {'roll':101, 'name':'John', 'percent':84.0}

with open("student.json", "wt") as fh:
    json.dump(d1, fh, indent=4)


d2 = {'roll':102, 'name':'Jill', 'marks': [81.5, 56.0,91.0], 
      'address': {'street':'ABC street', 'city':'Delhi'}}

with open('student2.json', 'wt') as fh:
    json.dump(d2, fh, indent=4)


with open('student2.json', 'rt') as fh:
    data = json.load(fh)

print(data)
print(type(data))

print(data["address"])
print(data["address"]["city"])

data["address"]["city"] = "Bangalore"
data["address"]["state"] = "Karnataka"

print(data)

with open("student2.json", "wt") as fh:
    json.dump(data, fh, indent=4)

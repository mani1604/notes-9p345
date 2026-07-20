# readlines()

with open("file1.txt", "rt") as fh:
    contents = fh.readlines()

print(contents)

for i in contents:
    print(i)


# WAP to count the occurance of 'e' or 'E' in file1.txt

with open("file1.txt", "rt") as fh:
    contents = fh.read()

res = contents.count('e') + contents.count('E')
print(res)


# WAP to count the occurance of 'e' or 'E' in each line of file1.txt

with open("file1.txt", "rt") as fh:
    contents = fh.readlines()

for line in contents:
    res = line.count('e') + line.count("E")
    print(res)

# 'a' or append mode

with open("file1.txt", "at") as fh:
    fh.write("\nNew content added.")


# Copy contents of file1.txt to a new file

with open("file1.txt", "rt") as fh:
    data = fh.read()

# with open("file2.txt", "xt") as fh:
#     fh.write(data)


# If we open an exiting file with 'x' mode, we get Error

# with open("file1.txt", "xt") as fh:
#     fh.write("some content")


# Using os module to check if file exists before creation
import os

print(os.path.exists("file3.txt"))

file_name = input("Enter a filename: ")
if os.path.exists(file_name):
    print("Cannot create! File already exist")
else:
    with open(file_name, 'xt') as fh:
        fh.write("some content")



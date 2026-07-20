import json

student_details = [{'roll': 101, 'name':'John', 'percent': 91.0},
                   {'roll': 102, 'name':'Jill', 'percent': 81.5},
                   {'roll': 103, 'name':'Alice', 'percent': 97.0}]

print(student_details)


with open("students.json", "wt") as fh:
    json.dump(student_details, fh, indent=4)


# From the file, print the names of the students who scored > 90

with open("students.json", "rt") as fh:
    data = json.load(fh)

# print(data)

students_90 = []
for i in data:
    if i['percent'] > 90:
        students_90.append(i["name"])

print(f"Students who secured more than 90%: {students_90}")


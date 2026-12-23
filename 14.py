# 14. Write a python program to create a dictionary and write codes/methods to access items, 
# keys, values, modify items, update item, remove item, iterate dictionary items and copy.(before the 13th number program)
student = {
    "name": "Rahul",
    "roll": 101,
    "course": "B.Tech CSE",
    "marks": 85
}

print("Original Dictionary:")
print(student)

print("\nAccessing item:")
print("Name:", student["name"])

print("\nKeys:")
print(student.keys())

print("\nValues:")
print(student.values())

print("\nItems:")
print(student.items())

student["marks"] = 90
print("\nAfter modifying marks:")
print(student)

student.update({"semester": 5})
print("\nAfter update:")
print(student)

student.pop("roll")
print("\nAfter removing roll:")
print(student)

print("\nIterating dictionary:")
for key, value in student.items():
    print(key, ":", value)

student_copy = student.copy()
print("\nCopied Dictionary:")
print(student_copy)
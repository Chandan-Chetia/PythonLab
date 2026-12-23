# 7. Write a python program that generates a students marksheet using list and display the 
# marksheet in a well formatted students grade card 
name = input("Enter student name: ")
roll = input("Enter roll number: ")

subjects = ["Python", "DBMS", "OS", "CN", "Math"]
marks = []

for subject in subjects:
    mark = int(input("Enter marks in " + subject + ": "))
    marks.append(mark)

total = sum(marks)
percentage = total / len(marks)

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "D"

print("\n========== MARKSHEET ==========")
print("Name       :", name)
print("Roll No.   :", roll)

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

print("Total      :", total)
print("Percentage :", percentage)
print("Grade      :", grade)
print("===============================")
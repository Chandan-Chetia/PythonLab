# 8. Write a python program that enters the multiple students information with marks of 
# individual subjects and displays one student information based on the search key. The
#  output should be a well formatted students grade card.
students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    roll = input("\nEnter roll number: ")
    name = input("Enter name: ")

    marks = []
    for subject in ["Python", "DBMS", "OS"]:
        marks.append(int(input("Enter " + subject + " marks: ")))

    students[roll] = [name, marks]

search = input("\nEnter roll number to search: ")

if search in students:
    name = students[search][0]
    marks = students[search][1]

    print("\n========== STUDENT GRADE CARD ==========")
    print("Roll No. :", search)
    print("Name     :", name)
    print("Python   :", marks[0])
    print("DBMS     :", marks[1])
    print("OS       :", marks[2])
    print("Total    :", sum(marks))
    print("========================================")
else:
    print("Student not found")
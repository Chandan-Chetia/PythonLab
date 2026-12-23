# 9. Develop a python program to enter the details of a student with course, and marks against
#  the subject alloted per course for multiple students. Show the marksheet for a particular 
#  student. 
# (input details of a student)
# (construct the course list and their respective subject list)
# (based on the course enter marks for the respective subjects) 
# (enter roll number to search the details for the students)
# (display in proper format)(use only tuple)
courses = (
    ("B.Tech CSE", ("Python", "DBMS", "Operating System")),
    ("B.Tech ECE", ("Digital Electronics", "Microprocessor", "Signals")),
    ("BBA", ("Management", "Economics", "Accounting"))
)

students = ()

n = int(input("Enter number of students: "))

for i in range(n):
    roll = input("\nEnter roll number: ")
    name = input("Enter name: ")

    print("Available Courses:")
    for j in range(len(courses)):
        print(j + 1, courses[j][0])

    choice = int(input("Select course: ")) - 1
    course = courses[choice][0]
    subjects = courses[choice][1]

    marks = ()

    for subject in subjects:
        mark = int(input("Enter marks in " + subject + ": "))
        marks = marks + (mark,)

    student = (roll, name, course, subjects, marks)
    students = students + (student,)

search = input("\nEnter roll number to search: ")

for student in students:
    if student[0] == search:
        print("\n========== STUDENT MARKSHEET ==========")
        print("Roll No. :", student[0])
        print("Name     :", student[1])
        print("Course   :", student[2])
        print("---------------------------------------")

        for i in range(len(student[3])):
            print(student[3][i], ":", student[4][i])

        print("Total    :", sum(student[4]))
        print("=======================================")
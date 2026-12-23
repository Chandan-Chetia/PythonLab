import matplotlib.pyplot as plt

n = int(input("Enter number of students: "))

names = []
marks = []

for i in range(n):
    name = input("Enter student name: ")
    mark = int(input("Enter marks: "))

    names.append(name)
    marks.append(mark)

# Line plot
plt.plot(names, marks, marker='o')
plt.title("Line Plot")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Bar chart
plt.bar(names, marks)
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
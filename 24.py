import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]

n = int(input("Enter first line values: "))
y1 = [n]

for i in range(4):
    y1.append(int(input("Enter value: ")))

m = int(input("Enter second line values: "))
y2 = [m]

for i in range(4):
    y2.append(int(input("Enter value: ")))

# Multiple lines with legend
plt.plot(x, y1, label="Line 1", marker='o')
plt.plot(x, y2, label="Line 2", marker='s')

plt.title("Multiple Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.legend()

plt.savefig("lineplot.png")
plt.show()

# Scatter plot
plt.scatter(x, y1)
plt.title("Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

plt.savefig("scatterplot.png")
plt.show()

print("Figures saved successfully.")
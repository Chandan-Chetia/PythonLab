# 1. Write a Python program using if-else , while and for loop statement.
num = int(input("Enter a number: "))

# If-else statement
if num > 0:
    print("The number is positive")
else:
    print("The number is negative or zero")

# While loop
print("\nNumbers from 1 to", num)
i = 1

while i <= num:
    print(i)
    i += 1

# For loop
print("\nMultiplication table of", num)

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
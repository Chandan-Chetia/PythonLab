# 2. Write a Python program where all operators are used to show their purpose.
# (Arithmetic operators, Assignment operators, Comparison operators, Logical operators, 
#  Identity operators, Membership operators, Bitwise operators)
a = 10
b = 3

print("ARITHMETIC OPERATORS")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

print("\nASSIGNMENT OPERATORS")
x = 10
print("x =", x)
x += 5
print("x += 5:", x)
x -= 2
print("x -= 2:", x)
x *= 2
print("x *= 2:", x)
x /= 2
print("x /= 2:", x)

print("\nCOMPARISON OPERATORS")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

print("\nLOGICAL OPERATORS")
print("a > 5 and b < 5:", a > 5 and b < 5)
print("a > 15 or b < 5:", a > 15 or b < 5)
print("not(a > b):", not(a > b))

print("\nIDENTITY OPERATORS")
p = [1, 2, 3]
q = p
r = [1, 2, 3]
print("p is q:", p is q)
print("p is r:", p is r)
print("p is not r:", p is not r)

print("\nMEMBERSHIP OPERATORS")
numbers = [1, 2, 3, 4, 5]
print("3 in numbers:", 3 in numbers)
print("8 not in numbers:", 8 not in numbers)

print("\nBITWISE OPERATORS")
print("a & b:", a & b)
print("a | b:", a | b)
print("a ^ b:", a ^ b)
print("~a:", ~a)
print("a << 1:", a << 1)
print("a >> 1:", a >> 1)
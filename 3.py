# 3. Write a Python program where all the string methods are used and shown on the output 
# screen in proper format.
text = "  Python Programming  "

print("Original String:", text)
print("capitalize():", text.capitalize())
print("casefold():", text.casefold())
print("upper():", text.upper())
print("lower():", text.lower())
print("title():", text.title())
print("strip():", text.strip())
print("lstrip():", text.lstrip())
print("rstrip():", text.rstrip())
print("replace():", text.replace("Python", "Java"))
print("find():", text.find("Python"))
print("count():", text.count("m"))
print("startswith():", text.startswith("  Python"))
print("endswith():", text.endswith("  "))
print("isalpha():", text.isalpha())
print("isdigit():", text.isdigit())
print("isalnum():", text.isalnum())
print("isspace():", text.isspace())

words = "Python is easy"
print("split():", words.split())

items = ["Python", "is", "easy"]
print("join():", " ".join(items))
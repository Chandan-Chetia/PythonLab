# 11. Write a python program to show all the functionalities of list methods.
numbers = [10, 20, 30, 40]

print("Original List:", numbers)

numbers.append(50)
print("append():", numbers)

numbers.insert(1, 15)
print("insert():", numbers)

numbers.extend([60, 70])
print("extend():", numbers)

numbers.remove(30)
print("remove():", numbers)

numbers.pop()
print("pop():", numbers)

print("index(40):", numbers.index(40))
print("count(20):", numbers.count(20))

numbers.sort()
print("sort():", numbers)

numbers.reverse()
print("reverse():", numbers)

copy_list = numbers.copy()
print("copy():", copy_list)

numbers.clear()
print("clear():", numbers)
# 12. Write a python program to demonstrate the operations or functions of set and display 
# the output with proper message/comments.
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("Set A:", A)
print("Set B:", B)

print("\nUnion:", A.union(B))
print("Intersection:", A.intersection(B))
print("Difference A-B:", A.difference(B))
print("Difference B-A:", B.difference(A))
print("Symmetric Difference:", A.symmetric_difference(B))

A.add(7)
print("\nAfter add(7):", A)

A.remove(7)
print("After remove(7):", A)

A.discard(10)
print("After discard(10):", A)

print("Is 3 present?", 3 in A)
print("Length of A:", len(A))

print("Is A subset of B?", A.issubset(B))
print("Is A superset of B?", A.issuperset(B))
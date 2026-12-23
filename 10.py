# 10. Write a python program using set to store the name of the students participating in 
# each event, the university is organizing two events:
#     1. AI inovation
#     2. Coding competition
# some student participated in one event while some particapated in both. The pragram should 
# find:
#     a. All students particapating in atleast one events.
#     b. Students particapating in both events.
#     c. Students particating in only AI events.
#     d. Students particapating only in the coding competition.
#     e. Students particapating in exactly one of the two events.
#     f. Check wheather all the AI events particapants are also coding events participants.
#     g. Add a newly resistered student to the AI event.
#     h. Remove a student who has withdraw from the coding competition.
#     i. Display the updated list of participated for both the events.
ai_students = {"Rahul", "Amit", "Priya", "Neha"}
coding_students = {"Amit", "Neha", "Rohan", "Karan"}

print("AI Innovation:", ai_students)
print("Coding Competition:", coding_students)

print("\na. At least one event:")
print(ai_students | coding_students)

print("\nb. Participating in both:")
print(ai_students & coding_students)

print("\nc. Only AI:")
print(ai_students - coding_students)

print("\nd. Only Coding:")
print(coding_students - ai_students)

print("\ne. Exactly one event:")
print(ai_students ^ coding_students)

print("\nf. Are all AI participants also in Coding?")
print(ai_students.issubset(coding_students))

ai_students.add("Ayan")
print("\ng. After adding Ayan to AI:")
print(ai_students)

coding_students.remove("Rohan")
print("\nh. After removing Rohan from Coding:")
print(coding_students)

print("\ni. Updated event lists:")
print("AI Innovation:", ai_students)
print("Coding Competition:", coding_students)
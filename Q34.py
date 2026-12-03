# Assignment 3 - Question 34
a = [10, 20, 30, 40]
pos = int(input("Index to remove: "))
if -len(a) <= pos < len(a):
    a.pop(pos)
print(a)

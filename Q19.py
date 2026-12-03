# Assignment 3 - Question 19
s = input("Enter a string: ")
for ch in dict.fromkeys(s):
    print(repr(ch), ":", s.count(ch))

# Assignment 3 - Question 2
s = input("Enter a string: ")
print("Vowels:", sum(1 for ch in s.lower() if ch in "aeiou"))

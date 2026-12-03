# Assignment 3 - Question 3
s = input("Enter a string: ")
v = sum(1 for ch in s.lower() if ch in "aeiou")
c = sum(1 for ch in s.lower() if ch.isalpha() and ch not in "aeiou")
print("Vowels:", v, "Consonants:", c)

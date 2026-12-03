# Assignment 3 - Question 18
words = input("Enter sentence: ").split()
print("Longest word:", max(words, key=len) if words else "No words")

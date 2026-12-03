# Assignment 3 - Question 37
a = [10, 40, 20, 50, 30]
b = sorted(set(a))
print("Second largest:", b[-2] if len(b) >= 2 else "Not available")

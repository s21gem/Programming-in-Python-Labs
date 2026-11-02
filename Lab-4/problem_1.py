# Lab 04 - Problem 1: Loop over a sequence using a for loop

fruits = ["apple", "banana", "cherry", "mango", "orange"]

print("Iterating over a list of items using a for loop:")
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# Lab 03 - Problem 1: Swap the values of two variables

a = input("Enter value for a: ")
b = input("Enter value for b: ")

print("Before swapping: a =", a, ", b =", b)

# Swapping using a temporary variable
temp = a
a = b
b = temp

print("After swapping:  a =", a, ", b =", b)
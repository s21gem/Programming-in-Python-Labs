# Lab 03 - Problem 3: Find the exponentiation of a number (base^exponent)

try:
    base = float(input("Enter base: "))
    exponent = int(input("Enter exponent: "))

    result = base ** exponent
    print(f"{base} to the power of {exponent} is: {result}")
except ValueError:
    print("Invalid input! Please enter numerical values.")

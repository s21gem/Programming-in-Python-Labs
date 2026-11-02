# Lab 04 - Problem 5: Print Fibonacci numbers below a given user input N

try:
    n = int(input("Enter an upper limit N: "))
    if n <= 0:
        print("Please enter a positive integer greater than 0.")
    else:
        print(f"Fibonacci numbers below {n}:")
        a, b = 0, 1
        fib_series = []
        while a < n:
            fib_series.append(a)
            a, b = b, a + b
        print(", ".join(map(str, fib_series)))
except ValueError:
    print("Invalid input! Please enter a valid integer.")

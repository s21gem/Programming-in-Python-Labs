# Lab 03 - Problem 2: Countdown from a user input number to zero using a while loop

try:
    num = int(input("Enter a starting number for countdown: "))
    if num < 0:
        print("Please enter a non-negative integer.")
    else:
        print(f"Countdown from {num} to 0:")
        while num >= 0:
            print(num)
            num -= 1
        print("Done!")
except ValueError:
    print("Invalid input! Please enter a valid integer.")

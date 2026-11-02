# Lab 04 - Problem 4: Find the sum of all prime numbers below 1000

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

total_sum = 0
count = 0

for n in range(2, 1000):
    if is_prime(n):
        total_sum += n
        count += 1

print(f"Total primes found below 1000: {count}")
print(f"Sum of all primes below 1000: {total_sum}")

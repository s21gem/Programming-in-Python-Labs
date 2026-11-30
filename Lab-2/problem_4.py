# Lab 02 - Problem 4: Check whether a character is a vowel

ch = input("Enter a character: ")

if ch.lower() in "aeiou" and len(ch) == 1:
    print("vowel")
else:
    print("not vowel")

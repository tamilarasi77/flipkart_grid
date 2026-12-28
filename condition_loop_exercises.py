
# Flipkart GRiD - Week 1
# Conditional Statements and Loop Exercises

# 1. Check whether a number is Positive, Negative or Zero

number = -8

if number > 0:
    print("1. Positive Number")
elif number < 0:
    print("1. Negative Number")
else:
    print("1. Zero")


# 2. Check whether a person is eligible to vote

age = 19

if age >= 18:
    print("2. Eligible to Vote")
else:
    print("2. Not Eligible to Vote")


# 3. Find the Largest of Three Numbers

a = 25
b = 40
c = 15

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("3. Largest Number:", largest)


# 4. Print Multiplication Table of a Number

number = 5

print("4. Multiplication Table")

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 5. Calculate the Factorial of a Number

number = 5
factorial = 1

for i in range(1, number + 1):
    factorial = factorial * i

print("5. Factorial:", factorial)

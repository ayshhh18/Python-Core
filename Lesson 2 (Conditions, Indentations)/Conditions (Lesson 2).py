#Conditions - Making decisions

# Example: Check if a person is eligible to vote based on age

#age = 18
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")


# Example: Check if a number is even or odd

number = int(input("Enter a number: "))

if number % 2 ==0:
    print(number, "is an even number.")
else:
    print(number, "is an odd number.")

# Example: Grading system based on marks

marks = int(input("Enter your marks (0-100): "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
elif marks >= 50:
    print("Grade: E")
else:
    print("Grade: F")

# Example: Check if a number is positive, negative, or zero

num = float(input("Enter a number: "))

if num > 0:
    print(num, "is a positive number.")
elif num < 0:
    print(num, "is a negative number.")
else:
    print("The number is zero.")
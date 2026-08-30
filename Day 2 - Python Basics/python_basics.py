# Day 2 - Python Basics
# Variables, data types, operators, loops and functions

# 1. Variables and data types
name = "Kamal"
age = 21
height = 5.8
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)

# 2. Operators
a = 10
b = 3

print("\nArithmetic operators:")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

# 3. Conditional statement
marks = 78

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"

print("\nMarks:", marks)
print("Grade:", grade)

# 4. For loop
print("\nFor loop:")
for i in range(1, 6):
    print(i)

# 5. While loop
print("\nWhile loop:")
count = 1
while count <= 5:
    print(count)
    count += 1

# 6. Function
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

scores = [80, 75, 90, 85, 70]
average = calculate_average(scores)

print("\nScores:", scores)
print("Average:", average)

# 7. Simple program - even or odd
number = 17

if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")

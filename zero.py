# print("Welcome to the ANUSHKA'S Python programming!")
# name = input("Please enter your name: ")
# print(f"Hello, {name}!")

# Check number is positive or negative
# number= int(input("Please enter a number: "))
# if number == 0:
#     print("The number is zero.")
# elif number > 0:
#     print("The number is positive.")
# else:
#     print("The number is negative.")

# Check if a number is even or odd
# number = int(input("Please enter a number: "))
# if number % 2 == 0:
#     print("The number is even.")
# else:
#     print("The number is odd.")

# Find greatest of three numbers
# num1 = int(input("Please enter the first number: "))
# num2 = int(input("Please enter the second number: "))
# num3 = int(input("Please enter the third number: "))
# if num1 >= num2 and num1 >= num3:
#     print(f"The greatest number is {num1}.")
# elif num2 >= num1 and num2 >= num3:
#     print(f"The greatest number is {num2}.")
# else:
#     print(f"The greatest number is {num3}.")

# Check if a year is a leap year
# year = int(input("Please enter a year: "))
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print(f"{year} is a leap year.")
# else:
#     print(f"{year} is not a leap year.")

# Check username and password
# username = input("Please enter your username: ")
# password = input("Please enter your password: ")
# if username == "admin" and password == "password123":
#     print("Login successful!")
# else:
#     print("Invalid username or password.")

#grade calculator
# marks = int(input("Please enter your marks: "))
# if marks >= 90:
#     print("Grade: A")
# elif marks >= 80:
#     print("Grade: B")
# elif marks >= 70:
#     print("Grade: C")
# elif marks >= 60:
#     print("Grade: D")
# else:
#     print("Grade: F")

########################### MINI PROJECTS ##############################################

#simple calculator

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = input("Enter choice (1/2/3/4): ")
if choice == '1':
    print(num1 + num2)
elif choice == '2':
    print(num1 - num2)
elif choice == '3':
    print(num1 * num2)
elif choice == '4':
    print(num1 / num2)
else:
    print("Invalid input")

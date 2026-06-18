# Program to perform basic arithmetic operations

# Take two numbers as input from the user
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Perform arithmetic operations
addition = first_number + second_number
subtraction = first_number - second_number
multiplication = first_number * second_number

# Display the results
print("\nResults:")
print("Addition =", addition)
print("Subtraction =", subtraction)
print("Multiplication =", multiplication)

# Handle division by zero
if second_number != 0:
    division = first_number / second_number
    print("Division =", division)
else:
    print("Division = Error! Cannot divide by zero.")
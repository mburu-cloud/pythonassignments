# Simple calculator for beginners

# Ask the user to enter two numbers
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

# Ask the user to choose a math operation
operation = input("Choose an operation (+, -, *, /): ")

# Perform the selected operation
if operation == '+':
    result = first_number + second_number
elif operation == '-':
    result = first_number - second_number
elif operation == '*':
    result = first_number * second_number
elif operation == '/':
    # Avoid division by zero
    if second_number != 0:
        result = first_number / second_number
    else:
        result = "Error: Cannot divide by zero."
else:
    result = "Invalid operation selected."

# Show the result
print("Result:", result)
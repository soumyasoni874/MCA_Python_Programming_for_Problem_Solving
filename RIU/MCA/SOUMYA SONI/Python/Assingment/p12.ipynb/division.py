# Program to perform division using exception handling

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    result = num1 / num2
    print("Result of division:", result)

except ValueError:
    print("Error: Please enter valid numeric values only.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

finally:
    print("Program execution completed.")

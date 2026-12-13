"""A simple calculator built with functions and beginner-friendly logic."""


def add(first_number, second_number):
    """Return the sum of two numbers."""
    return first_number + second_number


def subtract(first_number, second_number):
    """Return the difference between two numbers."""
    return first_number - second_number


def multiply(first_number, second_number):
    """Return the product of two numbers."""
    return first_number * second_number


def divide(first_number, second_number):
    """Return the quotient, or raise an error if dividing by zero."""
    if second_number == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return first_number / second_number


def calculate(operation, first_number, second_number):
    """Perform one of the supported operations using its symbol."""
    if operation == "+":
        return add(first_number, second_number)
    if operation == "-":
        return subtract(first_number, second_number)
    if operation == "*":
        return multiply(first_number, second_number)
    if operation == "/":
        return divide(first_number, second_number)
    raise ValueError("Unsupported operation. Choose +, -, *, or /.")


def main():
    print("Function-Based Calculator")
    print("Supported operations: +, -, *, /")

    try:
        first_number = float(input("Enter the first number: "))
        operation = input("Choose an operation (+, -, *, /): ").strip()
        second_number = float(input("Enter the second number: "))
        result = calculate(operation, first_number, second_number)
    except ZeroDivisionError as error:
        print(error)
    except ValueError as error:
        print(f"Invalid input: {error}")
    else:
        print(f"Result: {result}")


if __name__ == "__main__":
    main()

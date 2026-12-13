"""Five independent exercises for practicing Python programming logic."""


def add_numbers(first_number, second_number):
    """Return the sum of two numbers."""
    return first_number + second_number


def find_largest(first_number, second_number):
    """Return the larger number, or either number when they are equal."""
    if first_number >= second_number:
        return first_number
    return second_number


def is_eligible_to_vote(age):
    """Return whether a person is at least 18 years old."""
    return age >= 18


def calculate_factorial(number):
    """Return the factorial of a non-negative integer."""
    if number < 0:
        raise ValueError("Factorial is only defined here for non-negative integers.")

    result = 1
    for value in range(1, number + 1):
        result *= value
    return result


def reverse_string(text):
    """Return the text with its characters in reverse order."""
    return text[::-1]


def main():
    print("Exercise 1 - Addition:", add_numbers(12, 8))
    print("Exercise 2 - Largest number:", find_largest(14, 9))
    print("Exercise 3 - Voting eligible:", is_eligible_to_vote(20))
    print("Exercise 4 - Factorial of 5:", calculate_factorial(5))
    print("Exercise 5 - Reversed string:", reverse_string("Python"))


if __name__ == "__main__":
    main()

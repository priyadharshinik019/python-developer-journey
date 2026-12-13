"""Beginner-friendly examples of defining and calling Python functions."""


def greet_learner():
    """Print a greeting; this function does not need any input."""
    print("Hello! Welcome to your Python learning journey.")


def greet_person(name):
    """Print a personalized greeting using a parameter."""
    print(f"Hello, {name}!")


def add_numbers(first_number, second_number):
    """Return the sum so the caller can use the result."""
    return first_number + second_number


def main():
    greet_learner()
    greet_person("Python learner")

    total = add_numbers(5, 3)
    print(f"The returned sum is {total}.")


if __name__ == "__main__":
    main()

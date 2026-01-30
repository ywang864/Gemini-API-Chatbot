#!/usr/bin/env python3
"""Calculate the average of a list of numbers."""


def calculate_average(numbers):
    """Calculate and return the average of a list of numbers.

    Args:
        numbers: A list of numbers.

    Returns:
        The average of the numbers, or 0 if the list is empty.
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def main():
    """Main function to demonstrate average calculation."""
    # Example usage
    numbers = [10, 20, 30, 40, 50]
    avg = calculate_average(numbers)
    print(f"Numbers: {numbers}")
    print(f"Sum: {sum(numbers)}")
    print(f"Average: {avg}")

    # Interactive mode
    print("\n--- Interactive Mode ---")
    user_input = input("Enter numbers separated by spaces (or press Enter to skip): ")

    if user_input.strip():
        try:
            user_numbers = [float(x) for x in user_input.split()]
            user_avg = calculate_average(user_numbers)
            print(f"Your numbers: {user_numbers}")
            print(f"Sum: {sum(user_numbers)}")
            print(f"Average: {user_avg}")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")


if __name__ == "__main__":
    main()

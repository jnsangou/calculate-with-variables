"""
File_NAME: calculate-with-variables.py
Author: Jacques Nsangou
Date: 29JAN2026
Purpose:
This program asks the user to choose between radius and diameter,
then calculates the circumference of a circle rounded to 3 decimal places.
"""

PI = 3.14159


def calculate_with_variables():
    """Calculate the circumference using radius or diameter."""

    while True:
        choice = input(
            "Type 'r' for radius, 'd' for diameter, or 'q' to quit:\n"
        ).lower()

        if choice == "q":
            print("Goodbye 👋")
            break

        if choice not in ("r", "d"):
            print("Please type 'r', 'd', or 'q'")
            continue

        try:
            value = float(input("Enter the length: "))
            if value <= 0:
                print("Value must be greater than 0")
                continue
        except ValueError:
            print("Please enter a valid number")
            continue

        if choice == "r":
            circumference = 2 * PI * value
            label = "radius"
        else:
            circumference = PI * value
            label = "diameter"

        print(
            f"Using the {label} {value}, "
            f"the circumference is {circumference:.3f}"
        )


if __name__ == "__main__":
    calculate_with_variables()

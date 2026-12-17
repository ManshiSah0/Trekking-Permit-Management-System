"""Reusable functions for reading and checking user input."""


def get_positive_int(prompt):
    """Ask until the user enters a whole number above zero."""
    while True:
        text = input(prompt).strip()
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number.")
        else:
            if number > 0:
                return number
            print("The number must be greater than 0.")


def get_menu_choice(options):
    """Show a numbered menu and return the chosen number."""
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")

    while True:
        choice = get_positive_int("Choose an option: ")
        if choice <= len(options):
            return choice
        print(f"Choose a number from 1 to {len(options)}.")
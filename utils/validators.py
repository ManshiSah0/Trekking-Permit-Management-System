"""Reusable functions for reading and checking user input."""
import getpass
from datetime import date


def get_text(prompt):
    """Ask until the user enters some text."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This cannot be empty.")


def get_email():
    """Ask until the email has a basic valid shape."""
    while True:
        email = get_text("Email: ").lower()
        name, _, domain = email.partition("@")
        if name and "." in domain.strip(".") and " " not in email:
            return email
        print("Enter an email like name@example.com.")


def get_new_password():
    """Ask for a password twice and check its strength."""
    while True:
        password = getpass.getpass("New password: ")
        if (len(password) < 8
                or not any(c.isalpha() for c in password)
                or not any(c.isdigit() for c in password)):
            print("Use 8+ characters with a letter and a number.")
        elif password != getpass.getpass("Confirm password: "):
            print("Passwords do not match.")
        else:
            return password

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
        

def get_optional_positive_int(prompt):
    """Return a whole number above zero, or None if left blank."""
    while True:
        text = input(prompt).strip()
        if not text:
            return None
        try:
            number = int(text)
        except ValueError:
            print("Please enter a whole number, or leave blank.")
        else:
            if number > 0:
                return number
            print("The number must be greater than 0.")
            

def get_future_date(prompt):
    """Ask until the user enters a valid future date."""
    while True:
        text = input(prompt).strip()
        try:
            chosen = date.fromisoformat(text)
        except ValueError:
            print("Use the format YYYY-MM-DD, for example 2027-03-15.")
        else:
            if chosen > date.today():
                return chosen.isoformat()
            print("The date must be in the future.")
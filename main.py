"""Entry point for the Trekking Management System."""

import getpass

from menus.admin_menu import run_admin_menu
from menus.agency_menu import run_agency_menu
from menus.trekker_menu import run_trekker_menu
from services.authentication import Authentication
from services.file_database import FileDatabase
from utils.errors import DataFileError, TrekError
from utils.validators import (get_email, get_menu_choice,
                              get_new_password, get_text)

MAIN_MENU = ("Register", "Login", "Exit")
DATA_FILES = ("users.json", "agencies.json", "treks.json",
              "bookings.json", "permits.json")


def setup_admin(auth):
    if auth.has_admin():
        return
    print("\nFirst run: create the admin account.")
    auth.create_admin(get_text("Name: "), get_email(), get_new_password())


def register(auth):
    choice = get_menu_choice(("Trekker", "Agency", "Back"))
    if choice == 3:
        return
    role = "trekker" if choice == 1 else "agency"
    details = {"name": get_text("Name: "), "email": get_email(),
               "password": get_new_password()}
    if role == "agency":
        details["phone"] = get_text("Phone: ")
        details["address"] = get_text("Address: ")
    auth.register(role, **details)
    print("Registration successful.")


def run_dashboard(user):
    options = user.get_menu_options()
    while True:
        print(f"\n=== {user.role.upper()} DASHBOARD: {user.name} ===")
        if get_menu_choice(options) == len(options):
            print("Logged out.")
            return
        print("This feature is not built yet.")


def main():
    """Start the system and show the main menu."""
    try:
        for filename in DATA_FILES:
            FileDatabase(filename).initialise()
        auth = Authentication()
        setup_admin(auth)
    except DataFileError as error:
        print(f"Cannot start: {error}")
        return

    while True:
        print("\n=== TREKKING MANAGEMENT SYSTEM ===")
        choice = get_menu_choice(MAIN_MENU)
        if choice == 3:
            print("Goodbye!")
            break
        try:
            if choice == 1:
                register(auth)
            else:
                user = auth.login(get_text("Email: "),
                                  getpass.getpass("Password: "))
                if user.role == "admin":
                    run_admin_menu(user, auth)
                elif user.role == "agency":
                    run_agency_menu(user)
                else:
                    run_trekker_menu(user)
        except TrekError as error:
            print(error)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
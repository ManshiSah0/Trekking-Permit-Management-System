"""Entry point for the Trekking Management System."""

from utils.validators import get_menu_choice
from services.file_database import FileDatabase
from utils.errors import DataFileError

MAIN_MENU = ("Register", "Login", "Exit")
DATA_FILES = ("users.json", "agencies.json", "treks.json",
              "bookings.json", "permits.json")


def main():
    """Show the main menu until the user chooses Exit."""
    while True:
        print("\n=== TREKKING MANAGEMENT SYSTEM ===")
        choice = get_menu_choice(MAIN_MENU)
        if choice == 3:
            print("Goodbye!")
            break
        print("This feature is not built yet.")
        
    try:
        for filename in DATA_FILES:
            FileDatabase(filename).initialise()
    except DataFileError as error:
        print(f"Cannot start: {error}")
        return


if __name__ == "__main__":
    main()
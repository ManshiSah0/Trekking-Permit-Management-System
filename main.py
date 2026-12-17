"""Entry point for the Trekking Management System."""

from utils.validators import get_menu_choice

MAIN_MENU = ("Register", "Login", "Exit")


def main():
    """Show the main menu until the user chooses Exit."""
    while True:
        print("\n=== TREKKING MANAGEMENT SYSTEM ===")
        choice = get_menu_choice(MAIN_MENU)
        if choice == 3:
            print("Goodbye!")
            break
        print("This feature is not built yet.")


if __name__ == "__main__":
    main()
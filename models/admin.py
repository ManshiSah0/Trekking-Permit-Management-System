"""The administrator role."""

from models.user import User


class Admin(User):
    role = "admin"

    def get_menu_options(self):
        return ("Manage Users", "Manage Agencies", "View Treks",
                "View Bookings", "View Permits", "Generate Reports",
                "Logout")
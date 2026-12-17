"""The trekker (customer) role."""

from models.user import User


class Trekker(User):
    role = "trekker"

    def get_menu_options(self):
        return ("Browse Treks", "Search Treks", "Book Trek",
                "View My Bookings", "Change Booking", "Cancel Booking",
                "Apply for Permit", "Withdraw Permit",
                "Track Permit Status", "Logout")
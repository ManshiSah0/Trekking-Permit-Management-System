"""The permit officer role."""

from models.user import User


class PermitOfficer(User):
    role = "officer"

    def get_menu_options(self):
        return ("View Pending Applications", "Review Application",
                "Approve Application", "Reject Application",
                "View Application History", "Logout")
"""The trekking agency role."""

from models.user import User


class Agency(User):
    role = "agency"

    def __init__(self, user_id, name, email, password_hash, salt,
                 agency_id, phone, address, active=True):
        super().__init__(user_id, name, email, password_hash, salt, active)
        self._agency_id = agency_id
        self.phone = phone
        self.address = address

    @property
    def agency_id(self):
        return self._agency_id

    def to_agency_record(self):
        """Return the data to store in agencies.json."""
        return {"user_id": self.user_id, "phone": self.phone,
                "address": self.address}

    def get_menu_options(self):
        return ("Add Trek Package", "View My Packages", "Update Package",
                "Delete Package", "View Booking Requests",
                "Approve/Reject Booking", "Booking History",
                "Agency Information", "Logout")
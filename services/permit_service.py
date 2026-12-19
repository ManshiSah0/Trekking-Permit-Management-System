"""Permit application rules for trekkers."""

from models.booking import Booking
from models.permit_application import PermitApplication
from services.file_database import FileDatabase
from utils.errors import AuthorizationError, PermitError
from utils.security import require_role

ACTIVE = ("Pending", "Approved")


class PermitService:
    def __init__(self):
        self._permits = FileDatabase("permits.json")
        self._bookings = FileDatabase("bookings.json")
        self._treks = FileDatabase("treks.json")

    def apply(self, actor, booking_id):
        require_role(actor, "trekker")
        record = self._bookings.get(booking_id)
        if record["trekker_id"] != actor.user_id:
            raise AuthorizationError("That booking is not yours.")
        booking = Booking(booking_id, **record)
        if booking.status != "Approved":
            raise PermitError(
                "You can apply only for an Approved booking.")
        for permit in self._permits.load().values():
            if (permit["booking_id"] == booking_id
                    and permit["status"] in ACTIVE):
                raise PermitError(
                    "This booking already has an active application.")
        permit_type = self._treks.get(record["trek_id"])["permit_type"]
        application = PermitApplication("", booking_id, permit_type)
        return self._permits.add(application.to_record(), "P")

    def list_own(self, actor):
        require_role(actor, "trekker")
        mine = {key for key, r in self._bookings.load().items()
                if r["trekker_id"] == actor.user_id}
        return [PermitApplication(permit_id, **record)
                for permit_id, record in self._permits.load().items()
                if record["booking_id"] in mine]

    def withdraw(self, actor, permit_id):
        require_role(actor, "trekker")
        record = self._permits.get(permit_id)
        booking = self._bookings.get(record["booking_id"])
        if booking["trekker_id"] != actor.user_id:
            raise AuthorizationError("That application is not yours.")
        permit = PermitApplication(permit_id, **record)
        if permit.status != "Pending":
            raise PermitError("Only Pending applications can be withdrawn.")
        permit.cancel()
        self._permits.update(permit_id, {"status": permit.status})
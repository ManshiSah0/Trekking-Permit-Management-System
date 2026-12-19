"""Booking rules for trekkers."""

from datetime import date

from models.booking import Booking
from models.permit_application import PermitApplication
from services.file_database import FileDatabase
from utils.errors import AuthorizationError, BookingError
from utils.security import require_role

ACTIVE = ("Pending", "Approved")


class BookingService:
    def __init__(self):
        self._bookings = FileDatabase("bookings.json")
        self._treks = FileDatabase("treks.json")
        self._permits = FileDatabase("permits.json")

    def _places_taken(self, trek_id, start_date, ignore_id=""):
        """Count people in Pending and Approved bookings."""
        return sum(r["group_size"]
                   for key, r in self._bookings.load().items()
                   if r["trek_id"] == trek_id
                   and r["start_date"] == start_date
                   and r["status"] in ACTIVE and key != ignore_id)

    def _check_capacity(self, trek_id, start_date, group_size,
                        ignore_id=""):
        trek = self._treks.get(trek_id)
        if not trek["active"]:
            raise BookingError("That trek is not available.")
        if group_size <= 0:
            raise BookingError("Group size must be at least 1.")
        free = trek["max_group"] - self._places_taken(
            trek_id, start_date, ignore_id)
        if group_size > free:
            raise BookingError(
                f"Only {max(free, 0)} places left on that date.")
        return trek

    def _get_own(self, actor, booking_id):
        require_role(actor, "trekker")
        record = self._bookings.get(booking_id)
        if record["trekker_id"] != actor.user_id:
            raise AuthorizationError("That booking is not yours.")
        return Booking(booking_id, **record)

    def book(self, actor, trek_id, start_date, group_size):
        require_role(actor, "trekker")
        trek = self._check_capacity(trek_id, start_date, group_size)
        booking = Booking("", trek_id, actor.user_id, start_date,
                          group_size, trek["price"])
        return self._bookings.add(booking.to_record(), "B")

    def list_own(self, actor):
        """Return (booking, trek name) pairs for this trekker."""
        require_role(actor, "trekker")
        rows = []
        for booking_id, record in self._bookings.load().items():
            if record["trekker_id"] == actor.user_id:
                name = self._treks.get(record["trek_id"])["name"]
                rows.append((Booking(booking_id, **record), name))
        return rows

    def change(self, actor, booking_id, start_date, group_size):
        booking = self._get_own(actor, booking_id)
        if booking.status != "Pending":
            raise BookingError("Only Pending bookings can be changed.")
        self._check_capacity(booking.trek_id, start_date, group_size,
                             ignore_id=booking_id)
        booking.start_date = start_date
        booking.group_size = group_size
        self._bookings.update(booking_id, booking.to_record())

    def cancel(self, actor, booking_id):
        booking = self._get_own(actor, booking_id)
        if booking.start_date <= date.today().isoformat():
            raise BookingError("This trek has already started.")
        booking.cancel()
        self._bookings.update(booking_id, {"status": booking.status})
        for permit_id, record in self._permits.load().items():
            if (record["booking_id"] == booking_id
                    and record["status"] in ACTIVE):
                permit = PermitApplication(permit_id, **record)
                permit.cancel()
                self._permits.update(permit_id,
                                     {"status": permit.status})
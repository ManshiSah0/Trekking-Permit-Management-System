"""Trek package rules."""

from models.trek_package import TrekPackage
from services.file_database import FileDatabase
from utils.errors import AuthorizationError
from utils.security import require_role


class TrekService:
    def __init__(self):
        self._treks = FileDatabase("treks.json")
        self._bookings = FileDatabase("bookings.json")

    def create(self, actor, details):
        require_role(actor, "agency")
        trek = TrekPackage("", actor.agency_id, **details)
        return self._treks.add(trek.to_record(), "T")

    def list_own(self, actor):
        require_role(actor, "agency")
        return [TrekPackage(trek_id, **record)
                for trek_id, record in self._treks.load().items()
                if record["agency_id"] == actor.agency_id]

    def _get_own(self, actor, trek_id):
        require_role(actor, "agency")
        record = self._treks.get(trek_id)
        if record["agency_id"] != actor.agency_id:
            raise AuthorizationError("That package is not yours.")
        return record

    def update(self, actor, trek_id, changes):
        details = {**self._get_own(actor, trek_id), **changes}
        trek = TrekPackage(trek_id, **details)  # validates values
        self._treks.update(trek_id, trek.to_record())

    def delete(self, actor, trek_id):
        self._get_own(actor, trek_id)
        booked = any(b["trek_id"] == trek_id
                     for b in self._bookings.load().values())
        if booked:
            self._treks.update(trek_id, {"active": False})
            return "Package has bookings, so it was deactivated."
        self._treks.delete(trek_id)
        return "Package deleted."
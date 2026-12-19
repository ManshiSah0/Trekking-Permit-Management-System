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
        
    def list_active(self, actor):
        """Trekkers see only active packages."""
        require_role(actor, "trekker")
        return [TrekPackage(trek_id, **record)
                for trek_id, record in self._treks.load().items()
                if record["active"]]

    def routes(self, actor):
        """Unique routes, using a set to remove duplicates."""
        return sorted({trek.route for trek in self.list_active(actor)})

    def search(self, actor, keyword="", max_price=None, max_days=None,
               difficulty=""):
        """Return active treks that match every filter given."""
        keyword = keyword.lower()
        results = []
        for trek in self.list_active(actor):
            if (keyword and keyword not in trek.name.lower()
                    and keyword not in trek.route.lower()):
                continue
            if max_price is not None and trek.price > max_price:
                continue
            if max_days is not None and trek.days > max_days:
                continue
            if difficulty and trek.difficulty != difficulty:
                continue
            results.append(trek)
        return results

    def agency_name(self, agency_id):
        agency = FileDatabase("agencies.json").get(agency_id)
        return FileDatabase("users.json").get(agency["user_id"])["name"]
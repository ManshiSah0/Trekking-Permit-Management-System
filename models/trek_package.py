"""A trekking package offered by an agency."""

DIFFICULTIES = ("Easy", "Moderate", "Hard")
PERMIT_TYPES = ("TIMS Card", "National Park Permit",
                "Restricted Area Permit")


class TrekPackage:
    def __init__(self, trek_id, agency_id, name, route, days, price,
                 max_group, difficulty, permit_type, active=True):
        self.trek_id = trek_id
        self.agency_id = agency_id
        self.update_details(name, route, days, price, max_group,
                            difficulty, permit_type)
        self.active = active

    def update_details(self, name, route, days, price, max_group,
                       difficulty, permit_type):
        """Check all values, then store them."""
        if not name.strip() or not route.strip():
            raise ValueError("Name and route are required.")
        if days <= 0 or price <= 0 or max_group <= 0:
            raise ValueError("Days, price and group size must be above 0.")
        if difficulty not in DIFFICULTIES:
            raise ValueError("Unknown difficulty.")
        if permit_type not in PERMIT_TYPES:
            raise ValueError("Unknown permit type.")
        self.name = name.strip()
        self.route = route.strip()
        self.days = days
        self.price = price
        self.max_group = max_group
        self.difficulty = difficulty
        self.permit_type = permit_type

    def to_record(self):
        return {"agency_id": self.agency_id, "name": self.name,
                "route": self.route, "days": self.days,
                "price": self.price, "max_group": self.max_group,
                "difficulty": self.difficulty,
                "permit_type": self.permit_type, "active": self.active}
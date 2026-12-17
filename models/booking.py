"""A trekker's booking."""

from utils.errors import InvalidStatusError


class Booking:
    def __init__(self, booking_id, trek_id, trekker_id, start_date,
                 group_size, price_per_person, status="Pending"):
        self.booking_id = booking_id
        self.trek_id = trek_id
        self.trekker_id = trekker_id
        self.start_date = start_date
        self.group_size = group_size
        self.price_per_person = price_per_person
        self.__status = status

    @property
    def status(self):
        return self.__status

    def _change_status(self, new_status, allowed):
        if self.__status not in allowed:
            raise InvalidStatusError(
                f"A {self.__status} booking cannot become {new_status}.")
        self.__status = new_status

    def approve(self):
        self._change_status("Approved", ("Pending",))

    def reject(self):
        self._change_status("Rejected", ("Pending",))

    def cancel(self):
        self._change_status("Cancelled", ("Pending", "Approved"))

    def total_price(self):
        return self.group_size * self.price_per_person

    def to_record(self):
        return {"trek_id": self.trek_id, "trekker_id": self.trekker_id,
                "start_date": self.start_date,
                "group_size": self.group_size,
                "price_per_person": self.price_per_person,
                "status": self.status}
"""A permit application for one booking."""

from utils.errors import InvalidStatusError


class PermitApplication:
    def __init__(self, permit_id, booking_id, permit_type,
                 status="Pending", rejection_reason="", decided_by=""):
        self.permit_id = permit_id
        self.booking_id = booking_id
        self.permit_type = permit_type
        self.__status = status
        self.rejection_reason = rejection_reason
        self.decided_by = decided_by

    @property
    def status(self):
        return self.__status

    def _change_status(self, new_status, allowed):
        if self.__status not in allowed:
            raise InvalidStatusError(
                f"A {self.__status} permit cannot become {new_status}.")
        self.__status = new_status

    def approve(self, officer_id):
        self._change_status("Approved", ("Pending",))
        self.decided_by = officer_id

    def reject(self, officer_id, reason):
        if not reason.strip():
            raise ValueError("A rejection reason is required.")
        self._change_status("Rejected", ("Pending",))
        self.rejection_reason = reason.strip()
        self.decided_by = officer_id

    def cancel(self):
        self._change_status("Cancelled", ("Pending", "Approved"))

    def to_record(self):
        return {"booking_id": self.booking_id,
                "permit_type": self.permit_type, "status": self.status,
                "rejection_reason": self.rejection_reason,
                "decided_by": self.decided_by}
"""Account management for the admin."""

from services.file_database import FileDatabase
from utils.errors import (AuthorizationError, RecordNotFoundError,
                          RegistrationError)
from utils.security import require_role


class UserService:
    def __init__(self):
        self._users = FileDatabase("users.json")
        self._agencies = FileDatabase("agencies.json")

    def list_users(self, actor, role=None):
        require_role(actor, "admin")
        return [(user_id, r["name"], r["email"], r["role"], r["active"])
                for user_id, r in self._users.load().items()
                if role is None or r["role"] == role]

    def update_user(self, actor, user_id, name="", email=""):
        require_role(actor, "admin")
        self._users.get(user_id)
        changes = {}
        if name:
            changes["name"] = name
        if email:
            others = {r["email"] for key, r in self._users.load().items()
                      if key != user_id}
            if email in others:
                raise RegistrationError("That email is already used.")
            changes["email"] = email
        self._users.update(user_id, changes)

    def get_agency(self, actor, user_id):
        require_role(actor, "admin")
        for agency_id, record in self._agencies.load().items():
            if record["user_id"] == user_id:
                return agency_id, record
        raise RecordNotFoundError("Agency details not found.")

    def update_agency(self, actor, user_id, phone="", address=""):
        agency_id, _ = self.get_agency(actor, user_id)
        changes = {}
        if phone:
            changes["phone"] = phone
        if address:
            changes["address"] = address
        self._agencies.update(agency_id, changes)

    def set_active(self, actor, user_id, active):
        require_role(actor, "admin")
        if user_id == actor.user_id:
            raise AuthorizationError("You cannot change your own status.")
        self._users.update(user_id, {"active": active})

    def view_records(self, actor, filename):
        require_role(actor, "admin")
        return FileDatabase(filename).load()
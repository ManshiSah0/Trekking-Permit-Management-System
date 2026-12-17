"""Registration and login."""

import secrets

from models.admin import Admin
from models.agency import Agency
from models.permit_officer import PermitOfficer
from models.trekker import Trekker
from services.file_database import FileDatabase
from utils.errors import AuthenticationError, RegistrationError
from utils.security import hash_password, require_role

ROLES = {cls.role: cls for cls in (Admin, Agency, Trekker, PermitOfficer)}


class Authentication:
    def __init__(self):
        self._users = FileDatabase("users.json")
        self._agencies = FileDatabase("agencies.json")

    def has_admin(self):
        return any(record["role"] == "admin"
                   for record in self._users.load().values())

    def create_admin(self, name, email, password):
        """Used only for first-run setup."""
        if self.has_admin():
            raise RegistrationError("An admin already exists.")
        self._create_user("admin", name, email, password)

    def register(self, role, name, email, password,
                 phone="", address=""):
        """Public registration for trekkers and agencies only."""
        if role not in ("trekker", "agency"):
            raise RegistrationError("That role cannot self-register.")
        self._add_account(role, name, email, password, phone, address)

    def create_account(self, actor, role, name, email, password,
                       phone="", address=""):
        """Let an admin create accounts, including officers."""
        require_role(actor, "admin")
        if role not in ("trekker", "agency", "officer"):
            raise RegistrationError("That role cannot be created.")
        self._add_account(role, name, email, password, phone, address)

    def _add_account(self, role, name, email, password, phone, address):
        user_id = self._create_user(role, name, email, password)
        if role == "agency":
            self._agencies.add({"user_id": user_id, "phone": phone,
                                "address": address}, "A") 

    def _create_user(self, role, name, email, password):
        records = self._users.load()
        emails = {record["email"] for record in records.values()}
        email = email.strip().lower()
        if email in emails:
            raise RegistrationError("That email is already registered.")
        salt = secrets.token_hex(16)
        record = {"name": name.strip(), "email": email,
                  "password_hash": hash_password(password, salt),
                  "salt": salt, "role": role, "active": True}
        return self._users.add(record, "U")

    def login(self, email, password):
        """Return the user object if the details are correct."""
        email = email.strip().lower()
        for user_id, record in self._users.load().items():
            if record["email"] == email:
                user = self._build_user(user_id, record)
                if user.active and user.verify_password(password):
                    return user
        raise AuthenticationError(
            "Wrong email or password, or inactive account.")

    def _build_user(self, user_id, record):
        details = [user_id, record["name"], record["email"],
                   record["password_hash"], record["salt"]]
        if record["role"] == "agency":
            for agency_id, agency in self._agencies.load().items():
                if agency["user_id"] == user_id:
                    details += [agency_id, agency["phone"],
                                agency["address"]]
                    break
            else:
                raise AuthenticationError("Agency details are missing.")
        return ROLES[record["role"]](*details, active=record["active"])
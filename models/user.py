"""The abstract base class shared by all user roles."""

from abc import ABC, abstractmethod
import hmac

from utils.security import hash_password


class User(ABC):
    """A person who can log in. Create a subclass, not a User."""

    role = ""

    def __init__(self, user_id, name, email, password_hash, salt,
                 active=True):
        self._user_id = user_id
        self.name = name
        self._email = email
        self.__password_hash = password_hash
        self.__salt = salt
        self.__active = active

    @property
    def user_id(self):
        return self._user_id

    @property
    def email(self):
        return self._email

    @property
    def active(self):
        return self.__active

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    def verify_password(self, password):
        """Return True if the password is correct."""
        attempt = hash_password(password, self.__salt)
        return hmac.compare_digest(attempt, self.__password_hash)

    def deactivate(self):
        """Disable the account without deleting its history."""
        self.__active = False

    def to_record(self):
        """Return the data to store in users.json."""
        return {
            "name": self.name,
            "email": self.email,
            "password_hash": self.__password_hash,
            "salt": self.__salt,
            "role": self.role,
            "active": self.active,
        }

    @abstractmethod
    def get_menu_options(self):
        """Each role must return its own menu as a tuple."""
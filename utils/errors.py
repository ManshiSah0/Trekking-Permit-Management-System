"""Custom exceptions for the trekking system."""


class TrekError(Exception):
    """Base class for all errors in this project."""


class DataFileError(TrekError):
    """Raised when a data file cannot be read or written."""
    

class InvalidStatusError(TrekError):
    """Raised when a status change is not allowed."""

    
class RecordNotFoundError(TrekError):
    """Raised when an ID does not exist."""

    

class RegistrationError(TrekError):
    """Raised when an account cannot be created."""


class AuthenticationError(TrekError):
    """Raised when login fails."""


class AuthorizationError(TrekError):
    """Raised when a user is not allowed to do something."""


class BookingError(TrekError):
    """Raised when a booking request breaks a rule."""


class PermitError(TrekError):
    """Raised when a permit request breaks a rule."""
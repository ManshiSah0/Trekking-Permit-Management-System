"""Custom exceptions for the trekking system."""


class TrekError(Exception):
    """Base class for all errors in this project."""


class DataFileError(TrekError):
    """Raised when a data file cannot be read or written."""
    

class InvalidStatusError(TrekError):
    """Raised when a status change is not allowed."""

    
class RecordNotFoundError(TrekError):
    """Raised when an ID does not exist."""

    
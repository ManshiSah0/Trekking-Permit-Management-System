"""Password hashing."""

import hashlib
from utils.errors import AuthorizationError
ITERATIONS = 600_000


def hash_password(password, salt):
    """Return a slow, salted PBKDF2 hash as text."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"),
        bytes.fromhex(salt), ITERATIONS).hex()


def require_role(user, role):
    """Stop anyone without the required role."""
    if user.role != role:
        raise AuthorizationError("You are not allowed to do that.")
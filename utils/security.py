"""Password hashing."""

import hashlib

ITERATIONS = 600_000


def hash_password(password, salt):
    """Return a slow, salted PBKDF2 hash as text."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"),
        bytes.fromhex(salt), ITERATIONS).hex()
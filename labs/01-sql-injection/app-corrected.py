import hashlib
import hmac
import secrets
import sqlite3


_HASH_ALGORITHM = "pbkdf2_sha256"
_HASH_ITERATIONS = 600_000
_SALT_BYTES = 16
_HASH_BYTES = 32


def hash_password(password):
    """Create the password_hash value stored for a user."""
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    salt = secrets.token_bytes(_SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, _HASH_ITERATIONS, dklen=_HASH_BYTES
    )
    return (
        f"{_HASH_ALGORITHM}${_HASH_ITERATIONS}$"
        f"{salt.hex()}${digest.hex()}"
    )


def verify_password(password, stored_hash):
    """Verify a password against the encoded password_hash value."""
    if not isinstance(password, str) or not isinstance(stored_hash, str):
        return False

    try:
        algorithm, iterations_text, salt_hex, digest_hex = stored_hash.split("$")
        if algorithm != _HASH_ALGORITHM or int(iterations_text) != _HASH_ITERATIONS:
            return False

        salt = bytes.fromhex(salt_hex)
        expected_digest = bytes.fromhex(digest_hex)
        if len(salt) != _SALT_BYTES or len(expected_digest) != _HASH_BYTES:
            return False

        actual_digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), salt, _HASH_ITERATIONS, dklen=_HASH_BYTES
        )
    except (ValueError, TypeError):
        return False

    return hmac.compare_digest(actual_digest, expected_digest)


def auth(user, password):
    conn = sqlite3.connect("database.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (user,),
        )
        result = cursor.fetchone()
    finally:
        conn.close()

    if result and verify_password(password, result[0]):
        return "Access permitted"
    return "Access denied"

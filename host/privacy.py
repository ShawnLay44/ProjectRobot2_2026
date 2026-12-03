"""Keyed hashing for recognised face records."""

from __future__ import annotations

import hashlib
import hmac


def _normalise_secret(secret: str | bytes) -> bytes:
    if isinstance(secret, str):
        secret = secret.encode("utf-8")
    if not isinstance(secret, bytes):
        raise TypeError("secret must be str or bytes")
    if not secret:
        raise ValueError("secret must not be empty")
    return secret


def hash_face_record(face_id: int, secret: str | bytes) -> str:
    """Return a deterministic keyed SHA-256 digest for a face record.

    This is a course demonstration. Hashing a small face number is not
    equivalent to anonymising a biometric template.
    """
    if isinstance(face_id, bool) or not isinstance(face_id, int):
        raise TypeError("face_id must be an integer")
    if face_id < 0 or face_id > 99:
        raise ValueError("face_id must be between 0 and 99")

    key = _normalise_secret(secret)
    payload = "face-id:{:02d}".format(face_id).encode("ascii")
    return hmac.new(key, payload, hashlib.sha256).hexdigest()


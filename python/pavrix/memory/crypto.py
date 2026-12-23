"""Encrypted cross-session persistence helpers for PavMem (zero external deps)."""
from __future__ import annotations

import hashlib
import hmac


def _keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    out = bytearray()
    counter = 0
    while len(out) < length:
        block = hashlib.sha256(key + nonce + counter.to_bytes(4, "big")).digest()
        out.extend(block)
        counter += 1
    return bytes(out[:length])


def encrypt_at_rest(plaintext: bytes, key: bytes, nonce: bytes = b"pavmem-nonce-000") -> bytes:
    """Encrypt memory bytes with stream cipher + HMAC-SHA256 tag."""
    stream = _keystream(key, nonce, len(plaintext))
    cipher = bytes(a ^ b for a, b in zip(plaintext, stream))
    tag = hmac.new(key, nonce + cipher, hashlib.sha256).digest()
    return nonce + tag + cipher


def decrypt_at_rest(blob: bytes, key: bytes) -> bytes:
    """Verify HMAC-SHA256 tag and decrypt memory bytes."""
    nonce, tag, cipher = blob[:16], blob[16:48], blob[48:]
    expected = hmac.new(key, nonce + cipher, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        raise ValueError("PavMem authentication failed")
    stream = _keystream(key, nonce, len(cipher))
    return bytes(a ^ b for a, b in zip(cipher, stream))

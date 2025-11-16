"""
EYE-CODE Encryption Module
AES-GCM with PBKDF2-HMAC-SHA256 key derivation.
"""

import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import hashes, kdf.pbkdf2


def derive_key(password: bytes, salt: bytes, length: int = 32) -> bytes:
    """
    Derive a symmetric key from password + salt using PBKDF2.
    """
    kdf_instance = kdf.pbkdf2.PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=length,
        salt=salt,
        iterations=390_000,
    )
    return kdf_instance.derive(password)


def encrypt(data: bytes, password: str) -> bytes:
    """
    Encrypt bytes → returns: salt || nonce || ciphertext+tag
    """
    salt = os.urandom(16)
    key = derive_key(password.encode(), salt)
    nonce = os.urandom(12)
    aes = AESGCM(key)
    ct = aes.encrypt(nonce, data, None)
    return salt + nonce + ct


def decrypt(blob: bytes, password: str) -> bytes:
    """
    Reverse of encrypt().
    """
    salt = blob[:16]
    nonce = blob[16:28]
    ct = blob[28:]
    key = derive_key(password.encode(), salt)
    aes = AESGCM(key)
    return aes.decrypt(nonce, ct, None)

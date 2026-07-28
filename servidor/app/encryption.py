import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from app.config import settings

def encrypt_text(text: str) -> str:
    key = settings.ENCRYPTION_KEY
    nonce = os.urandom(12)
    aead = AESGCM(key)
    ciphertext = aead.encrypt(nonce, text.encode(), None)
    return base64.b64encode(nonce + ciphertext).decode()

def decrypt_text(token: str) -> str:
    key = settings.ENCRYPTION_KEY
    data = base64.b64decode(token)
    nonce = data[:12]
    ciphertext = data[12:]
    aead = AESGCM(key)
    plaintext = aead.decrypt(nonce, ciphertext, None)
    return plaintext.decode()
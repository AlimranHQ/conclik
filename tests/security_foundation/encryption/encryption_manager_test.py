from app.core.security_foundation.encryption.encryption_manager import EncryptionManager


crypto = EncryptionManager()

encrypted = crypto.encrypt(
    "conclik_secret"
)

print(encrypted)

decrypted = crypto.decrypt(
    encrypted["encrypted"]
)

print(decrypted)

assert decrypted["data"] == "conclik_secret"

print("PASS | Encryption Foundation")

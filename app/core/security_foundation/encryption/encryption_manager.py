import base64


class EncryptionManager:

    def encrypt(self, data):

        encoded = base64.b64encode(
            data.encode()
        ).decode()

        return {
            "status": "encryption_complete",
            "encrypted": encoded
        }


    def decrypt(self, encrypted):

        decoded = base64.b64decode(
            encrypted.encode()
        ).decode()

        return {
            "status": "decryption_complete",
            "data": decoded
        }

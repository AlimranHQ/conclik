class SecretManager:

    def __init__(self):
        self.secrets = {}

    def store(self, name, value):

        self.secrets[name] = value

        return {
            "status": "secret_stored",
            "name": name,
            "count": len(self.secrets)
        }

    def retrieve(self, name):

        return {
            "status": "secret_retrieved",
            "name": name,
            "available": name in self.secrets
        }

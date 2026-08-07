class SharedContextEngine:

    def __init__(self):
        self.context = {}

    def update(self, key, value):

        self.context[key] = value

        return {
            "status": "context_updated",
            "key": key,
            "value": value
        }

    def get(self, key):

        return {
            "status": "context_loaded",
            "key": key,
            "value": self.context.get(key)
        }

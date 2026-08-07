class ConfigurationManager:

    def __init__(self):
        self.configurations = {}

    def set(self, key, value):

        self.configurations[key] = value

        return {
            "status": "configuration_saved",
            "key": key,
            "value": value,
            "count": len(self.configurations)
        }

    def get(self, key):

        return {
            "status": "configuration_loaded",
            "key": key,
            "value": self.configurations.get(key)
        }

    def list_configurations(self):

        return {
            "status": "configurations_available",
            "configurations": self.configurations,
            "count": len(self.configurations)
        }

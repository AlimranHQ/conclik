class EmergenceRegistry:

    def __init__(self):
        self.emergences = {}


    def register(self, name, emergence_type):

        self.emergences[name] = {
            "type": emergence_type,
            "active": True
        }

        return {
            "status": "emergence_registered",
            "emergence": name,
            "type": emergence_type,
            "count": len(self.emergences)
        }


    def list_emergences(self):

        return {
            "status": "emergences_available",
            "emergences": self.emergences,
            "count": len(self.emergences)
        }

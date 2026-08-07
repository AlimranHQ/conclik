class AutonomyCoordinationRegistry:

    def __init__(self):
        self.autonomies = {}


    def register(self, name, autonomy_type):

        self.autonomies[name] = {
            "type": autonomy_type,
            "active": True
        }

        return {
            "status": "autonomy_registered",
            "autonomy": name,
            "type": autonomy_type,
            "count": len(self.autonomies)
        }


    def list_autonomies(self):

        return {
            "status": "autonomies_available",
            "autonomies": self.autonomies,
            "count": len(self.autonomies)
        }

class EvolutionRegistry:

    def __init__(self):
        self.evolutions = {}


    def register(self, name, evolution_type):

        self.evolutions[name] = {
            "type": evolution_type,
            "active": True
        }

        return {
            "status": "evolution_registered",
            "evolution": name,
            "type": evolution_type,
            "count": len(self.evolutions)
        }


    def list_evolutions(self):

        return {
            "status": "evolutions_available",
            "evolutions": self.evolutions,
            "count": len(self.evolutions)
        }

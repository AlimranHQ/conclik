class AdaptationRegistry:

    def __init__(self):
        self.adaptations = {}


    def register(self, name, adaptation_type):

        self.adaptations[name] = {
            "type": adaptation_type,
            "active": True
        }

        return {
            "status": "adaptation_registered",
            "adaptation": name,
            "type": adaptation_type,
            "count": len(self.adaptations)
        }


    def list_adaptations(self):

        return {
            "status": "adaptations_available",
            "adaptations": self.adaptations,
            "count": len(self.adaptations)
        }

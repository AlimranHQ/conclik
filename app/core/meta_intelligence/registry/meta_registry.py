class MetaRegistry:

    def __init__(self):
        self.intelligences = {}


    def register(self, name, intelligence_type):

        self.intelligences[name] = {
            "type": intelligence_type,
            "active": True
        }

        return {
            "status": "meta_intelligence_registered",
            "intelligence": name,
            "type": intelligence_type,
            "count": len(self.intelligences)
        }


    def list_intelligences(self):

        return {
            "status": "meta_intelligences_available",
            "intelligences": self.intelligences,
            "count": len(self.intelligences)
        }

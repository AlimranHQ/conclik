class ReflectionRegistry:

    def __init__(self):
        self.reflections = {}


    def register(self, name, reflection_type):

        self.reflections[name] = {
            "type": reflection_type,
            "active": True
        }

        return {
            "status": "reflection_registered",
            "reflection": name,
            "type": reflection_type,
            "count": len(self.reflections)
        }


    def list_reflections(self):

        return {
            "status": "reflections_available",
            "reflections": self.reflections,
            "count": len(self.reflections)
        }

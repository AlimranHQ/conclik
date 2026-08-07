class CognitiveRegistry:

    def __init__(self):
        self.cognitive_components = {}


    def register(self, name, component_type):

        self.cognitive_components[name] = {
            "type": component_type,
            "active": True
        }

        return {
            "status": "cognitive_component_registered",
            "component": name,
            "type": component_type,
            "count": len(self.cognitive_components)
        }


    def list_components(self):

        return {
            "status": "cognitive_components_available",
            "components": self.cognitive_components,
            "count": len(self.cognitive_components)
        }

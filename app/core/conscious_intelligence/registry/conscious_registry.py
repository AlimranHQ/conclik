class ConsciousRegistry:

    def __init__(self):
        self.conscious_components = {}


    def register(self, name, component_type):

        self.conscious_components[name] = {
            "type": component_type,
            "active": True
        }

        return {
            "status": "conscious_component_registered",
            "component": name,
            "type": component_type,
            "count": len(self.conscious_components)
        }


    def list_components(self):

        return {
            "status": "conscious_components_available",
            "components": self.conscious_components,
            "count": len(self.conscious_components)
        }

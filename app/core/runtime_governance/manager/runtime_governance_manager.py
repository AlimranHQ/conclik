class RuntimeGovernanceManager:

    def __init__(self):
        self.components = {}

    def register(self, name, component_type):

        self.components[name] = {
            "type": component_type,
            "active": True
        }

        return {
            "status": "component_registered",
            "component": name,
            "type": component_type,
            "count": len(self.components)
        }


    def check(self, name):

        component = self.components.get(name)

        return {
            "status": "governance_checked",
            "component": name,
            "active": component["active"] if component else False
        }


    def list_components(self):

        return {
            "status": "governed_components_available",
            "components": self.components,
            "count": len(self.components)
        }

class EvolutionCapabilityRegistry:

    def __init__(self):
        self.capabilities = {}


    def register(self, name, capability_type):

        self.capabilities[name] = {
            "type": capability_type,
            "active": True
        }

        return {
            "status": "evolution_capability_registered",
            "capability": name,
            "type": capability_type,
            "count": len(self.capabilities)
        }


    def list_capabilities(self):

        return {
            "status": "evolution_capabilities_available",
            "capabilities": self.capabilities,
            "count": len(self.capabilities)
        }

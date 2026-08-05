from app.core.capability_framework.registry.capability_registry import CapabilityRegistry

class CapabilityManager:

    def __init__(self):
        self.registry = CapabilityRegistry()

    def enable(self, capability):
        self.registry.register(capability)

    def capabilities(self):
        return self.registry.status()

    def health(self):
        return {
            "status": "capability_manager_ready",
            "registry": self.capabilities()
        }

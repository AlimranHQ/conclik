from app.core.capability_framework.registry.capability_registry import CapabilityRegistry

class GraphicsCapability:

    def __init__(self):
        self.registry = CapabilityRegistry()

    def register(self):
        self.registry.register("graphics_design")

        return {
            "status": "graphics_capability_ready",
            "registry": self.registry.list_capabilities()
        }

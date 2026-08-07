from app.core.service_runtime.registry.service_registry import ServiceRegistry


class ServiceDiscovery:

    def __init__(self):
        self.registry = ServiceRegistry()

    def discover(self, service_name):

        self.registry.register(
            service_name,
            "1.0"
        )

        service = self.registry.services.get(service_name)

        return {
            "status": "service_discovered",
            "service": service_name,
            "details": service,
            "available": service is not None
        }

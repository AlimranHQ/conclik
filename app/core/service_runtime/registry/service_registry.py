class ServiceRegistry:

    def __init__(self):
        self.services = {}

    def register(self, name, version):

        self.services[name] = {
            "version": version,
            "active": True
        }

        return {
            "status": "service_registered",
            "service": name,
            "version": version,
            "count": len(self.services)
        }

    def list_services(self):

        return {
            "status": "services_available",
            "services": self.services,
            "count": len(self.services)
        }

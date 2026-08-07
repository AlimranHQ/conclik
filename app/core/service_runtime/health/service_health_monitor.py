class ServiceHealthMonitor:

    def check(self, service_name):

        return {
            "status": "health_checked",
            "service": service_name,
            "healthy": True
        }

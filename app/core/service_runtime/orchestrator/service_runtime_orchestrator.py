from app.core.service_runtime.registry.service_registry import ServiceRegistry
from app.core.service_runtime.discovery.service_discovery import ServiceDiscovery
from app.core.service_runtime.health.service_health_monitor import ServiceHealthMonitor
from app.core.service_runtime.communication.service_communication import ServiceCommunication


class ServiceRuntimeOrchestrator:

    def __init__(self):

        self.registry = ServiceRegistry()
        self.discovery = ServiceDiscovery()
        self.health = ServiceHealthMonitor()
        self.communication = ServiceCommunication()


    def run(self):

        registration = self.registry.register(
            "KnowledgeService",
            "1.0"
        )

        discovery = self.discovery.discover(
            "KnowledgeService"
        )

        health = self.health.check(
            "KnowledgeService"
        )

        message = self.communication.send(
            "KnowledgeService",
            "SearchService",
            "Analyze Enterprise AI Report"
        )

        return {
            "status": "service_runtime_ready",
            "registration": registration,
            "discovery": discovery,
            "health": health,
            "communication": message
        }

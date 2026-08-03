from datetime import datetime, timedelta

from .cluster_registry import ClusterRegistry


class HealthMonitor:
    def __init__(self, registry: ClusterRegistry, timeout_seconds: int = 30):
        self.registry = registry
        self.timeout = timedelta(seconds=timeout_seconds)

    def check(self):
        now = datetime.utcnow()

        for node in self.registry.list_nodes():
            if now - node.last_heartbeat > self.timeout:
                node.status = "offline"
            else:
                node.status = "online"

from typing import Dict

from .cluster_registry import ClusterRegistry
from .cluster_state import ClusterState


class ClusterMetrics:
    def __init__(
        self,
        registry: ClusterRegistry,
        state: ClusterState,
    ):
        self.registry = registry
        self.state = state

    def summary(self) -> Dict[str, object]:
        nodes = self.registry.list_nodes()
        online = self.registry.online_nodes()

        return {
            "total_nodes": len(nodes),
            "online_nodes": len(online),
            "leader_id": self.state.leader_id,
            "cluster_status": self.state.cluster_status,
        }

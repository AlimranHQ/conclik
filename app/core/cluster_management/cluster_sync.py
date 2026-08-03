from typing import Dict, Any

from .cluster_state import ClusterState
from .cluster_registry import ClusterRegistry


class ClusterSync:
    def __init__(
        self,
        registry: ClusterRegistry,
        state: ClusterState,
    ):
        self.registry = registry
        self.state = state

    def export_state(self) -> Dict[str, Any]:
        return {
            "cluster_status": self.state.cluster_status,
            "leader_id": self.state.leader_id,
            "metadata": self.state.metadata,
            "nodes": [
                {
                    "node_id": node.node_id,
                    "host": node.host,
                    "port": node.port,
                    "role": node.role,
                    "status": node.status,
                }
                for node in self.registry.list_nodes()
            ],
        }

    def import_state(self, data: Dict[str, Any]) -> None:
        self.state.cluster_status = data.get(
            "cluster_status",
            "unknown",
        )

        self.state.leader_id = data.get(
            "leader_id"
        )

        self.state.metadata = data.get(
            "metadata",
            {},
        )

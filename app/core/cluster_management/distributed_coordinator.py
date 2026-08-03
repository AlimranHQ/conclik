from typing import Any, Dict, Optional

from .cluster_manager import ClusterManager


class DistributedCoordinator:
    def __init__(self, cluster_manager: ClusterManager):
        self.cluster_manager = cluster_manager

    def get_leader(self) -> Optional[str]:
        return self.cluster_manager.state.leader_id

    def coordinate(self, command: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        leader = self.get_leader()

        return {
            "command": command,
            "leader": leader,
            "payload": payload,
            "status": "accepted",
        }

    def broadcast(self, event: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        nodes = self.cluster_manager.online_nodes()

        return {
            "event": event,
            "target_nodes": [
                node.node_id for node in nodes
            ],
            "payload": payload,
            "status": "broadcasted",
        }

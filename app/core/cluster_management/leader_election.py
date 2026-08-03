from typing import Optional

from .cluster_registry import ClusterRegistry
from .cluster_node import ClusterNode


class LeaderElection:
    def __init__(self, registry: ClusterRegistry):
        self.registry = registry

    def elect(self) -> Optional[ClusterNode]:
        online_nodes = self.registry.online_nodes()

        if not online_nodes:
            return None

        leader = min(online_nodes, key=lambda node: node.node_id)
        leader.role = "leader"

        for node in online_nodes:
            if node.node_id != leader.node_id:
                node.role = "worker"

        return leader

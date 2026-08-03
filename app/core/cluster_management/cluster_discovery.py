from typing import Dict, List

from .cluster_node import ClusterNode
from .cluster_registry import ClusterRegistry


class ClusterDiscovery:
    def __init__(self, registry: ClusterRegistry):
        self.registry = registry

    def discover(self) -> List[ClusterNode]:
        return self.registry.list_nodes()

    def register_node(
        self,
        node_id: str,
        host: str,
        port: int,
        role: str = "worker",
    ) -> ClusterNode:
        node = ClusterNode(
            node_id=node_id,
            host=host,
            port=port,
            role=role,
        )

        self.registry.register(node)

        return node

    def snapshot(self) -> Dict[str, object]:
        return {
            "nodes": [
                {
                    "node_id": node.node_id,
                    "host": node.host,
                    "port": node.port,
                    "role": node.role,
                    "status": node.status,
                }
                for node in self.registry.list_nodes()
            ]
        }

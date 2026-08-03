from .cluster_node import ClusterNode
from .cluster_registry import ClusterRegistry


class ClusterManager:
    def __init__(self):
        self.registry = ClusterRegistry()

    def add_node(self, node_id: str, host: str, port: int, role: str = "worker") -> ClusterNode:
        node = ClusterNode(
            node_id=node_id,
            host=host,
            port=port,
            role=role,
        )
        self.registry.register(node)
        return node

    def remove_node(self, node_id: str) -> None:
        self.registry.unregister(node_id)

    def heartbeat(self, node_id: str) -> bool:
        node = self.registry.get(node_id)
        if node is None:
            return False

        node.heartbeat()
        return True

    def online_nodes(self):
        return self.registry.online_nodes()

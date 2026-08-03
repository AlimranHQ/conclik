from typing import Dict, List, Optional

from .cluster_node import ClusterNode


class ClusterRegistry:
    def __init__(self):
        self._nodes: Dict[str, ClusterNode] = {}

    def register(self, node: ClusterNode) -> None:
        self._nodes[node.node_id] = node

    def unregister(self, node_id: str) -> None:
        self._nodes.pop(node_id, None)

    def get(self, node_id: str) -> Optional[ClusterNode]:
        return self._nodes.get(node_id)

    def list_nodes(self) -> List[ClusterNode]:
        return list(self._nodes.values())

    def online_nodes(self) -> List[ClusterNode]:
        return [
            node for node in self._nodes.values()
            if node.status == "online"
        ]

from typing import Dict, Any


class ConnectionManager:
    def __init__(self):
        self._connections: Dict[str, Dict[str, Any]] = {}

    def add_connection(self, node_id: str, metadata: Dict[str, Any]) -> None:
        self._connections[node_id] = dict(metadata)

    def remove_connection(self, node_id: str) -> None:
        self._connections.pop(node_id, None)

    def get_connection(self, node_id: str):
        return self._connections.get(node_id)

    def is_connected(self, node_id: str) -> bool:
        return node_id in self._connections

    def list_connections(self):
        return dict(self._connections)

    def status(self):
        return {
            "active_connections": len(self._connections),
        }

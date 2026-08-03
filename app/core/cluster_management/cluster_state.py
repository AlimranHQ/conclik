from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class ClusterState:
    cluster_status: str = "initializing"
    leader_id: Optional[str] = None
    metadata: Dict[str, str] = field(default_factory=dict)

    def set_leader(self, node_id: str) -> None:
        self.leader_id = node_id

    def remove_leader(self) -> None:
        self.leader_id = None

    def update_status(self, status: str) -> None:
        self.cluster_status = status

    def update_metadata(self, key: str, value: str) -> None:
        self.metadata[key] = value

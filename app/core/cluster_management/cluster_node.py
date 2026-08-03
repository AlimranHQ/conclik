from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ClusterNode:
    node_id: str
    host: str
    port: int
    role: str = "worker"
    status: str = "offline"
    last_heartbeat: datetime = field(default_factory=datetime.utcnow)

    def heartbeat(self):
        self.last_heartbeat = datetime.utcnow()
        self.status = "online"

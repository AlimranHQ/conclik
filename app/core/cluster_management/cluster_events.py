from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict


@dataclass
class ClusterEvent:
    event_type: str
    node_id: str
    timestamp: datetime = field(default_factory=datetime.utcnow)
    metadata: Dict[str, Any] = field(default_factory=dict)


class ClusterEvents:
    NODE_JOIN = "node_join"
    NODE_LEAVE = "node_leave"
    HEARTBEAT = "heartbeat"
    LEADER_ELECTED = "leader_elected"
    FAILOVER = "failover"

from typing import Any, Dict, Optional


class ConsensusEngine:
    def __init__(self):
        self.current_leader: Optional[str] = None
        self.term: int = 0
        self.state: str = "initialized"

    def set_leader(self, node_id: str) -> None:
        self.current_leader = node_id
        self.term += 1
        self.state = "leader_active"

    def validate_command(
        self,
        command: Dict[str, Any],
    ) -> bool:
        if self.current_leader is None:
            return False

        return True

    def get_status(self) -> Dict[str, Any]:
        return {
            "leader": self.current_leader,
            "term": self.term,
            "state": self.state,
        }

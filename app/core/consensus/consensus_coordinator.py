from typing import Any, Dict

from .consensus_engine import ConsensusEngine


class ConsensusCoordinator:
    def __init__(
        self,
        engine: ConsensusEngine,
    ):
        self.engine = engine

    def elect_leader(self, node_id: str) -> Dict[str, Any]:
        self.engine.set_leader(node_id)

        return {
            "leader": node_id,
            "status": "elected",
            "term": self.engine.term,
        }

    def approve_command(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        approved = self.engine.validate_command(
            command
        )

        return {
            "approved": approved,
            "command": command,
            "leader": self.engine.current_leader,
        }

    def status(self) -> Dict[str, Any]:
        return self.engine.get_status()

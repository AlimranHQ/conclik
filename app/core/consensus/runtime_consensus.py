from typing import Any, Dict

from .consensus_orchestrator import ConsensusOrchestrator


class RuntimeConsensus:
    def __init__(
        self,
        orchestrator: ConsensusOrchestrator,
    ):
        self.orchestrator = orchestrator

    def ensure_leader(
        self,
        node_id: str,
    ) -> Dict[str, Any]:
        return self.orchestrator.elect_leader(
            node_id
        )

    def dispatch(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        return self.orchestrator.execute(
            command
        )

    def health(self) -> Dict[str, Any]:
        return self.orchestrator.status()

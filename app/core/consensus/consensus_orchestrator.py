from typing import Any, Dict

from .consensus_engine import ConsensusEngine
from .consensus_coordinator import ConsensusCoordinator
from .distributed_consensus import DistributedConsensus


class ConsensusOrchestrator:
    def __init__(self):
        self.engine = ConsensusEngine()

        self.coordinator = ConsensusCoordinator(
            self.engine
        )

        self.consensus = DistributedConsensus(
            self.coordinator
        )

    def elect_leader(
        self,
        node_id: str,
    ) -> Dict[str, Any]:
        return self.coordinator.elect_leader(
            node_id
        )

    def execute(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        return self.consensus.execute(
            command
        )

    def status(self) -> Dict[str, Any]:
        return self.consensus.state()

from typing import Dict, Any

from app.core.consensus.consensus_engine import ConsensusEngine

from .cluster_state import ClusterState


class ConsensusAdapter:
    def __init__(
        self,
        engine: ConsensusEngine,
        state: ClusterState,
    ):
        self.engine = engine
        self.state = state

    def sync_leader(self) -> None:
        if self.state.leader_id:
            self.engine.set_leader(
                self.state.leader_id
            )

    def validate(
        self,
        command: Dict[str, Any],
    ) -> bool:
        self.sync_leader()

        return self.engine.validate_command(
            command
        )

    def status(self) -> Dict[str, Any]:
        self.sync_leader()

        return self.engine.get_status()

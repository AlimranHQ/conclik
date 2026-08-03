from typing import Any, Dict

from .consensus_coordinator import ConsensusCoordinator


class DistributedConsensus:
    def __init__(
        self,
        coordinator: ConsensusCoordinator,
    ):
        self.coordinator = coordinator

    def execute(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        approval = self.coordinator.approve_command(
            command
        )

        if not approval["approved"]:
            return {
                "status": "rejected",
                "command": command,
            }

        return {
            "status": "accepted",
            "command": command,
            "leader": approval["leader"],
        }

    def state(self) -> Dict[str, Any]:
        return self.coordinator.status()

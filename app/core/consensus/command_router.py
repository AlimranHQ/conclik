from typing import Any, Dict

from .command_pipeline import CommandPipeline


class CommandRouter:
    def __init__(
        self,
        pipeline: CommandPipeline,
    ):
        self.pipeline = pipeline

    def route(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        result = self.pipeline.process(command)

        return {
            "route": "consensus_pipeline",
            "status": result["status"],
            "leader": result.get("leader"),
            "command": result["command"],
        }

    def health(self) -> Dict[str, Any]:
        return self.pipeline.health()

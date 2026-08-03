from typing import Any, Dict

from .runtime_consensus import RuntimeConsensus


class CommandPipeline:
    def __init__(
        self,
        runtime: RuntimeConsensus,
    ):
        self.runtime = runtime

    def process(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        result = self.runtime.dispatch(command)

        return {
            "status": result["status"],
            "leader": result.get("leader"),
            "command": command,
        }

    def health(self) -> Dict[str, Any]:
        return self.runtime.health()

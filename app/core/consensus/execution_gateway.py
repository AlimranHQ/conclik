from typing import Any, Dict

from .command_router import CommandRouter


class ExecutionGateway:
    def __init__(
        self,
        router: CommandRouter,
    ):
        self.router = router

    def execute(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        routed = self.router.route(command)

        return {
            "status": routed["status"],
            "leader": routed["leader"],
            "route": routed["route"],
            "command": routed["command"],
        }

    def health(self) -> Dict[str, Any]:
        return self.router.health()

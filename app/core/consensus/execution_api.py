from typing import Any, Dict

from .execution_gateway import ExecutionGateway


class ExecutionAPI:
    def __init__(
        self,
        gateway: ExecutionGateway,
    ):
        self.gateway = gateway

    def submit(
        self,
        command: Dict[str, Any],
    ) -> Dict[str, Any]:
        return self.gateway.execute(command)

    def status(self) -> Dict[str, Any]:
        return self.gateway.health()

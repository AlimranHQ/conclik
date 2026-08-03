from typing import Any, Dict

from .execution_engine import ExecutionEngine


class TaskDispatcher:
    def __init__(
        self,
        engine: ExecutionEngine,
    ):
        self.engine = engine

    def dispatch(
        self,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        return self.engine.execute(task)

    def status(self) -> Dict[str, Any]:
        return self.engine.status()

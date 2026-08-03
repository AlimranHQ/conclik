from typing import Any, Dict


class ExecutionEngine:
    def __init__(self):
        self._running = False
        self._executed = 0

    def start(self) -> Dict[str, Any]:
        self._running = True
        return {
            "status": "running",
            "executed": self._executed,
        }

    def execute(
        self,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        if not self._running:
            return {
                "status": "engine_not_running",
                "task": task,
            }

        self._executed += 1

        return {
            "status": "accepted",
            "task": task,
            "execution_id": self._executed,
        }

    def stop(self) -> Dict[str, Any]:
        self._running = False
        return {
            "status": "stopped",
            "executed": self._executed,
        }

    def status(self) -> Dict[str, Any]:
        return {
            "running": self._running,
            "executed": self._executed,
        }

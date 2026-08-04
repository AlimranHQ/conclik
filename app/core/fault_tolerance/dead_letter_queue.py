from typing import Any, Dict, List


class DeadLetterQueue:
    def __init__(self):
        self._queue: List[Dict[str, Any]] = []

    def push(self, task: Dict[str, Any]) -> Dict[str, Any]:
        self._queue.append(task)
        return {
            "status": "queued",
            "size": len(self._queue),
        }

    def items(self) -> List[Dict[str, Any]]:
        return list(self._queue)

    def status(self) -> Dict[str, int]:
        return {
            "queued_tasks": len(self._queue),
        }

from typing import Any, Dict, List


class ExecutionQueue:
    def __init__(self):
        self._queue: List[Dict[str, Any]] = []

    def enqueue(
        self,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        self._queue.append(task)

        return {
            "status": "queued",
            "size": len(self._queue),
        }

    def dequeue(self):
        if not self._queue:
            return None

        return self._queue.pop(0)

    def size(self) -> int:
        return len(self._queue)

    def status(self) -> Dict[str, Any]:
        return {
            "queued": len(self._queue),
        }

from typing import Any, Dict

from .execution_queue import ExecutionQueue


class ExecutionScheduler:
    def __init__(
        self,
        queue: ExecutionQueue,
    ):
        self.queue = queue

    def schedule(
        self,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        return self.queue.enqueue(task)

    def next_task(self):
        return self.queue.dequeue()

    def status(self) -> Dict[str, Any]:
        return self.queue.status()

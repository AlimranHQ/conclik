from typing import Any, Dict, Optional

from .worker_pool import WorkerPool
from .worker_health import WorkerHealth


class WorkerAssignment:
    def __init__(
        self,
        pool: WorkerPool,
        health: WorkerHealth,
    ):
        self.pool = pool
        self.health = health

    def assign(
        self,
        task: Dict[str, Any],
    ) -> Optional[Dict[str, Any]]:
        workers = len(self.pool.workers())

        for _ in range(workers):
            worker = self.pool.acquire()

            if worker and self.health.is_healthy(worker["id"]):
                return {
                    "status": "assigned",
                    "worker": worker["id"],
                    "task": task,
                }

        return None

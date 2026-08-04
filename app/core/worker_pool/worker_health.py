from typing import Dict


class WorkerHealth:
    def __init__(self):
        self._health = {}

    def update(self, worker_id: str, healthy: bool) -> Dict[str, str]:
        self._health[worker_id] = healthy

        return {
            "status": "updated",
            "worker": worker_id,
        }

    def is_healthy(self, worker_id: str) -> bool:
        return self._health.get(worker_id, False)

    def status(self):
        return {
            "workers": len(self._health),
            "healthy": sum(
                1 for value in self._health.values() if value
            ),
        }

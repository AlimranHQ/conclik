from typing import Any, Dict, List


class WorkerManager:
    def __init__(self):
        self._workers: List[str] = []

    def register(
        self,
        worker_id: str,
    ) -> Dict[str, Any]:
        if worker_id not in self._workers:
            self._workers.append(worker_id)

        return {
            "status": "registered",
            "worker": worker_id,
        }

    def workers(self) -> List[str]:
        return list(self._workers)

    def status(self) -> Dict[str, Any]:
        return {
            "workers": len(self._workers),
            "registered": self.workers(),
        }

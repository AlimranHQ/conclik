from typing import Any, Dict, List, Optional


class WorkerPool:
    def __init__(self):
        self._workers: List[Dict[str, Any]] = []
        self._next_index = 0

    def register(self, worker_id: str) -> Dict[str, Any]:
        worker = {
            "id": worker_id,
            "status": "idle",
        }

        self._workers.append(worker)

        return {
            "status": "registered",
            "worker": worker_id,
        }

    def acquire(self) -> Optional[Dict[str, Any]]:
        if not self._workers:
            return None

        worker = self._workers[self._next_index % len(self._workers)]
        self._next_index += 1

        return worker

    def workers(self) -> List[Dict[str, Any]]:
        return list(self._workers)

    def status(self) -> Dict[str, Any]:
        return {
            "workers": len(self._workers),
            "available": len(self._workers),
        }

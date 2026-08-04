from typing import Any, Dict, List


class LoadBalancer:
    def __init__(self):
        self._workers: List[str] = []
        self._index = 0

    def register(self, worker_id: str) -> None:
        if worker_id not in self._workers:
            self._workers.append(worker_id)

    def workers(self) -> List[str]:
        return list(self._workers)

    def next_worker(self) -> str:
        if not self._workers:
            raise RuntimeError("No workers registered")

        worker = self._workers[self._index]
        self._index = (self._index + 1) % len(self._workers)
        return worker

    def status(self) -> Dict[str, Any]:
        return {
            "workers": len(self._workers),
            "strategy": "round_robin",
        }

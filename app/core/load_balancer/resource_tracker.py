from typing import Dict


class ResourceTracker:
    def __init__(self):
        self._workers: Dict[str, int] = {}

    def update_load(self, worker_id: str, load: int) -> None:
        self._workers[worker_id] = load

    def get_load(self, worker_id: str) -> int:
        return self._workers.get(worker_id, 0)

    def all_loads(self) -> Dict[str, int]:
        return dict(self._workers)

    def status(self):
        return {
            "tracked_workers": len(self._workers),
        }

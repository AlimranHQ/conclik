from app.core.load_balancer.least_loaded_strategy import LeastLoadedStrategy
from app.core.load_balancer.resource_tracker import ResourceTracker


class ResourceScheduler:
    def __init__(self):
        self._tracker = ResourceTracker()
        self._strategy = LeastLoadedStrategy()

    def update_worker(self, worker_id: str, load: int) -> None:
        self._tracker.update_load(worker_id, load)

    def schedule(self) -> str:
        workers = self._tracker.all_loads()
        return self._strategy.select(workers)

    def status(self):
        return {
            "strategy": "least_loaded",
            "workers": len(self._tracker.all_loads()),
        }

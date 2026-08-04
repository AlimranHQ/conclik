from typing import Dict


class AutoRebalancer:
    def __init__(self, threshold: int = 10):
        self.threshold = threshold

    def needs_rebalance(self, workers: Dict[str, int]) -> bool:
        if not workers:
            return False

        return max(workers.values()) >= self.threshold

    def overloaded_workers(self, workers: Dict[str, int]):
        return [
            worker
            for worker, load in workers.items()
            if load >= self.threshold
        ]

    def status(self):
        return {
            "component": "auto_rebalancer",
            "threshold": self.threshold,
        }

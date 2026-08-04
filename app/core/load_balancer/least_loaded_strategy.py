from typing import Dict


class LeastLoadedStrategy:
    def select(self, workers: Dict[str, int]) -> str:
        if not workers:
            raise RuntimeError("No workers available")

        return min(workers, key=workers.get)

    def status(self):
        return {
            "strategy": "least_loaded",
        }

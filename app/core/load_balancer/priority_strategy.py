from typing import Dict


class PriorityStrategy:
    def select(self, workers: Dict[str, int]) -> str:
        if not workers:
            raise RuntimeError("No workers available")

        return max(workers, key=workers.get)

    def status(self):
        return {
            "strategy": "priority",
        }

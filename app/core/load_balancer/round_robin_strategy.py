from typing import List


class RoundRobinStrategy:
    def __init__(self):
        self._index = 0

    def select(self, workers: List[str]) -> str:
        if not workers:
            raise RuntimeError("No workers available")

        worker = workers[self._index]
        self._index = (self._index + 1) % len(workers)
        return worker

    def status(self):
        return {
            "strategy": "round_robin",
            "index": self._index,
        }

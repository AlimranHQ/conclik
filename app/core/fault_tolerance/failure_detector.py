from typing import Dict


class FailureDetector:
    def __init__(self):
        self._failures = {}

    def report(self, worker_id: str) -> Dict[str, int]:
        self._failures[worker_id] = self._failures.get(worker_id, 0) + 1

        return {
            "worker": worker_id,
            "failures": self._failures[worker_id],
        }

    def failures(self, worker_id: str) -> int:
        return self._failures.get(worker_id, 0)

    def status(self):
        return {
            "tracked_workers": len(self._failures),
            "total_failures": sum(self._failures.values()),
        }

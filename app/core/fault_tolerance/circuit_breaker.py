from typing import Dict


class CircuitBreaker:
    def __init__(self, threshold: int = 3):
        self.threshold = threshold
        self._failures = {}
        self._open = set()

    def record_failure(self, worker_id: str):
        count = self._failures.get(worker_id, 0) + 1
        self._failures[worker_id] = count

        if count >= self.threshold:
            self._open.add(worker_id)

        return {
            "worker": worker_id,
            "failures": count,
            "open": worker_id in self._open,
        }

    def is_open(self, worker_id: str) -> bool:
        return worker_id in self._open

    def reset(self, worker_id: str):
        self._failures[worker_id] = 0
        self._open.discard(worker_id)

    def status(self) -> Dict[str, int]:
        return {
            "tracked": len(self._failures),
            "open_circuits": len(self._open),
        }

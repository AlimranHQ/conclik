from typing import Dict


class PerformanceTracker:
    def __init__(self):
        self._performance: Dict[str, float] = {}

    def record(self, operation: str, duration: float) -> None:
        self._performance[operation] = duration

    def get_duration(self, operation: str) -> float:
        return self._performance.get(operation, 0.0)

    def all_performance(self) -> Dict[str, float]:
        return dict(self._performance)

    def average_duration(self) -> float:
        if not self._performance:
            return 0.0

        return sum(self._performance.values()) / len(self._performance)

    def status(self):
        return {
            "tracked_operations": len(self._performance),
        }

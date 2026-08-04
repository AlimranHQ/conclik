from typing import Dict


class MetricsCollector:
    def __init__(self):
        self._metrics: Dict[str, int] = {}

    def increment(self, name: str, value: int = 1) -> None:
        self._metrics[name] = self._metrics.get(name, 0) + value

    def get(self, name: str) -> int:
        return self._metrics.get(name, 0)

    def all_metrics(self) -> Dict[str, int]:
        return dict(self._metrics)

    def status(self):
        return {
            "metrics_count": len(self._metrics),
        }

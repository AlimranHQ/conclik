from typing import Dict


class HealthMonitor:
    def __init__(self):
        self._health: Dict[str, str] = {}

    def update(self, component: str, status: str) -> None:
        self._health[component] = status

    def get_status(self, component: str) -> str:
        return self._health.get(component, "unknown")

    def all_status(self) -> Dict[str, str]:
        return dict(self._health)

    def is_healthy(self, component: str) -> bool:
        return self.get_status(component) == "healthy"

    def status(self):
        return {
            "tracked_components": len(self._health),
        }

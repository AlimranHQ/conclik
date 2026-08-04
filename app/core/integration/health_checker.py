from typing import Dict


class HealthChecker:
    def __init__(self):
        self._checks: Dict[str, bool] = {}

    def set_status(self, component: str, healthy: bool) -> None:
        self._checks[component] = healthy

    def is_healthy(self, component: str) -> bool:
        return self._checks.get(component, False)

    def overall_health(self) -> bool:
        return all(self._checks.values()) if self._checks else True

    def status(self):
        return {
            "components": len(self._checks),
            "healthy": self.overall_health(),
        }

from typing import Dict


class RuntimeValidator:
    def __init__(self):
        self._checks: Dict[str, bool] = {}

    def set_check(self, name: str, passed: bool) -> None:
        self._checks[name] = passed

    def get_check(self, name: str) -> bool:
        return self._checks.get(name, False)

    def validate(self) -> bool:
        return all(self._checks.values()) if self._checks else True

    def status(self):
        return {
            "checks": len(self._checks),
            "valid": self.validate(),
        }

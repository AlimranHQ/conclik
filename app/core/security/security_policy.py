from typing import Dict, Any


class SecurityPolicyManager:
    def __init__(self):
        self._policies: Dict[str, Any] = {}

    def set_policy(self, name: str, value: Any) -> None:
        self._policies[name] = value

    def get_policy(self, name: str):
        return self._policies.get(name)

    def remove_policy(self, name: str) -> None:
        self._policies.pop(name, None)

    def has_policy(self, name: str) -> bool:
        return name in self._policies

    def all_policies(self) -> Dict[str, Any]:
        return dict(self._policies)

    def status(self):
        return {
            "policies_count": len(self._policies),
        }

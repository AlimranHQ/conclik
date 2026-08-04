from typing import Dict, List


class AuthorizationManager:
    def __init__(self):
        self._roles: Dict[str, List[str]] = {}

    def assign_role(self, identity: str, role: str) -> None:
        if identity not in self._roles:
            self._roles[identity] = []

        if role not in self._roles[identity]:
            self._roles[identity].append(role)

    def has_role(self, identity: str, role: str) -> bool:
        return role in self._roles.get(identity, [])

    def get_roles(self, identity: str) -> List[str]:
        return list(self._roles.get(identity, []))

    def remove_role(self, identity: str, role: str) -> None:
        if identity in self._roles:
            if role in self._roles[identity]:
                self._roles[identity].remove(role)

    def status(self):
        return {
            "managed_identities": len(self._roles),
        }

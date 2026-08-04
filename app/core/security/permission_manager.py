from typing import Dict, List


class PermissionManager:
    def __init__(self):
        self._permissions: Dict[str, List[str]] = {}

    def grant(self, identity: str, permission: str) -> None:
        if identity not in self._permissions:
            self._permissions[identity] = []

        if permission not in self._permissions[identity]:
            self._permissions[identity].append(permission)

    def revoke(self, identity: str, permission: str) -> None:
        if identity in self._permissions:
            if permission in self._permissions[identity]:
                self._permissions[identity].remove(permission)

    def has_permission(self, identity: str, permission: str) -> bool:
        return permission in self._permissions.get(identity, [])

    def get_permissions(self, identity: str) -> List[str]:
        return list(self._permissions.get(identity, []))

    def status(self):
        return {
            "managed_identities": len(self._permissions),
        }

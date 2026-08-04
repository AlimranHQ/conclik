from typing import Dict


class AuthenticationManager:
    def __init__(self):
        self._identities: Dict[str, str] = {}

    def register(self, identity: str, credential: str) -> None:
        self._identities[identity] = credential

    def authenticate(self, identity: str, credential: str) -> bool:
        return self._identities.get(identity) == credential

    def remove(self, identity: str) -> None:
        self._identities.pop(identity, None)

    def status(self):
        return {
            "registered_identities": len(self._identities),
        }

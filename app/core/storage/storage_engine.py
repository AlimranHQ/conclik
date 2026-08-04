from typing import Dict, Any


class StorageEngine:
    def __init__(self):
        self._storage: Dict[str, Any] = {}

    def save(self, key: str, value: Any) -> None:
        self._storage[key] = value

    def get(self, key: str):
        return self._storage.get(key)

    def delete(self, key: str) -> None:
        self._storage.pop(key, None)

    def exists(self, key: str) -> bool:
        return key in self._storage

    def all_data(self) -> Dict[str, Any]:
        return dict(self._storage)

    def status(self):
        return {
            "stored_items": len(self._storage),
        }

from typing import Dict, Any, List


class DataStore:
    def __init__(self):
        self._collections: Dict[str, Dict[str, Any]] = {}

    def create_collection(self, name: str) -> None:
        if name not in self._collections:
            self._collections[name] = {}

    def insert(self, collection: str, key: str, value: Any) -> None:
        if collection not in self._collections:
            self.create_collection(collection)

        self._collections[collection][key] = value

    def get(self, collection: str, key: str):
        if collection not in self._collections:
            return None

        return self._collections[collection].get(key)

    def delete(self, collection: str, key: str) -> None:
        if collection in self._collections:
            self._collections[collection].pop(key, None)

    def list_collection(self, collection: str) -> List[Any]:
        if collection not in self._collections:
            return []

        return list(self._collections[collection].values())

    def status(self):
        return {
            "collections": len(self._collections),
            "records": sum(
                len(items)
                for items in self._collections.values()
            ),
        }

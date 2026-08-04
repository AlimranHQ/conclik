from app.core.storage.storage_engine import StorageEngine
from app.core.storage.data_store import DataStore
from app.core.storage.state_manager import StateManager
from app.core.storage.storage_policy import StoragePolicyManager


class StorageCoordinator:
    def __init__(self):
        self.storage_engine = StorageEngine()
        self.data_store = DataStore()
        self.state_manager = StateManager()
        self.policies = StoragePolicyManager()

    def save_data(self, key, value):
        self.storage_engine.save(
            key,
            value
        )

    def get_data(self, key):
        return self.storage_engine.get(
            key
        )

    def insert_record(self, collection, key, value):
        self.data_store.insert(
            collection,
            key,
            value
        )

    def get_record(self, collection, key):
        return self.data_store.get(
            collection,
            key
        )

    def save_state(self, component, state):
        self.state_manager.save_state(
            component,
            state
        )

    def get_state(self, component):
        return self.state_manager.get_state(
            component
        )

    def set_policy(self, name, value):
        self.policies.set_policy(
            name,
            value
        )

    def get_policy(self, name):
        return self.policies.get_policy(
            name
        )

    def status(self):
        return {
            "storage_engine": self.storage_engine.status(),
            "data_store": self.data_store.status(),
            "state_manager": self.state_manager.status(),
            "policies": self.policies.status(),
        }

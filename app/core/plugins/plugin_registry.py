from typing import Dict, Any


class PluginRegistry:
    def __init__(self):
        self._registry: Dict[str, Dict[str, Any]] = {}

    def register(self, plugin_id: str, metadata: Dict[str, Any]) -> None:
        self._registry[plugin_id] = dict(metadata)

    def unregister(self, plugin_id: str) -> None:
        self._registry.pop(plugin_id, None)

    def exists(self, plugin_id: str) -> bool:
        return plugin_id in self._registry

    def get(self, plugin_id: str):
        return self._registry.get(plugin_id)

    def list_plugins(self):
        return dict(self._registry)

    def status(self):
        return {
            "registered_plugins": len(self._registry),
        }

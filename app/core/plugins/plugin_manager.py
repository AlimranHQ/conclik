from typing import Dict, Any


class PluginManager:
    def __init__(self):
        self._plugins: Dict[str, Dict[str, Any]] = {}

    def register_plugin(self, name: str, config: Dict[str, Any]) -> None:
        self._plugins[name] = dict(config)

    def get_plugin(self, name: str):
        return self._plugins.get(name)

    def has_plugin(self, name: str) -> bool:
        return name in self._plugins

    def unregister_plugin(self, name: str) -> None:
        self._plugins.pop(name, None)

    def list_plugins(self):
        return dict(self._plugins)

    def status(self):
        return {
            "plugins": len(self._plugins),
        }

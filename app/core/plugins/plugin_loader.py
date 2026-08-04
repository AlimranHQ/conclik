from typing import Dict, Any


class PluginLoader:
    def __init__(self):
        self._loaded_plugins: Dict[str, Dict[str, Any]] = {}

    def load_plugin(self, name: str, config: Dict[str, Any]) -> None:
        self._loaded_plugins[name] = dict(config)

    def unload_plugin(self, name: str) -> None:
        self._loaded_plugins.pop(name, None)

    def is_loaded(self, name: str) -> bool:
        return name in self._loaded_plugins

    def get_plugin(self, name: str):
        return self._loaded_plugins.get(name)

    def status(self):
        return {
            "loaded_plugins": len(self._loaded_plugins),
        }

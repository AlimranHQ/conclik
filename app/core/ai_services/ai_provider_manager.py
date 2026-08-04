from typing import Dict, Any


class AIProviderManager:
    def __init__(self):
        self._providers: Dict[str, Dict[str, Any]] = {}

    def register_provider(self, name: str, config: Dict[str, Any]) -> None:
        self._providers[name] = dict(config)

    def remove_provider(self, name: str) -> None:
        self._providers.pop(name, None)

    def get_provider(self, name: str):
        return self._providers.get(name)

    def has_provider(self, name: str) -> bool:
        return name in self._providers

    def list_providers(self):
        return dict(self._providers)

    def status(self):
        return {
            "providers": len(self._providers),
        }

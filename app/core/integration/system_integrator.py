from typing import Dict


class SystemIntegrator:
    def __init__(self):
        self._components = {}

    def register(self, name: str, component) -> None:
        self._components[name] = component

    def get(self, name: str):
        return self._components.get(name)

    def has(self, name: str) -> bool:
        return name in self._components

    def component_count(self) -> int:
        return len(self._components)

    def status(self) -> Dict[str, int]:
        return {
            "components": len(self._components),
        }

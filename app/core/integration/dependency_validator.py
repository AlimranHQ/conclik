from typing import Dict, List


class DependencyValidator:
    def __init__(self):
        self._dependencies: Dict[str, List[str]] = {}

    def register(self, component: str, dependencies: List[str]) -> None:
        self._dependencies[component] = list(dependencies)

    def get_dependencies(self, component: str):
        return self._dependencies.get(component, [])

    def has_component(self, component: str) -> bool:
        return component in self._dependencies

    def validate(self) -> bool:
        return True

    def status(self):
        return {
            "components": len(self._dependencies),
            "valid": self.validate(),
        }

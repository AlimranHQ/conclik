from typing import Dict, Any


class StateManager:
    def __init__(self):
        self._states: Dict[str, Dict[str, Any]] = {}

    def save_state(self, component: str, state: Dict[str, Any]) -> None:
        self._states[component] = dict(state)

    def get_state(self, component: str):
        return self._states.get(component)

    def update_state(self, component: str, key: str, value: Any) -> None:
        if component not in self._states:
            self._states[component] = {}

        self._states[component][key] = value

    def remove_state(self, component: str) -> None:
        self._states.pop(component, None)

    def has_state(self, component: str) -> bool:
        return component in self._states

    def all_states(self):
        return dict(self._states)

    def status(self):
        return {
            "managed_components": len(self._states),
        }

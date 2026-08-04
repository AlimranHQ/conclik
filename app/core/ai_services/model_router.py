from typing import Dict, Any


class ModelRouter:
    def __init__(self):
        self._models: Dict[str, Dict[str, Any]] = {}
        self._default_model = None

    def register_model(self, name: str, config: Dict[str, Any]) -> None:
        self._models[name] = dict(config)

    def set_default_model(self, name: str) -> None:
        if name in self._models:
            self._default_model = name

    def get_model(self, name: str):
        return self._models.get(name)

    def get_default_model(self):
        if self._default_model:
            return self._models.get(
                self._default_model
            )

        return None

    def remove_model(self, name: str) -> None:
        self._models.pop(name, None)

        if self._default_model == name:
            self._default_model = None

    def list_models(self):
        return dict(self._models)

    def status(self):
        return {
            "models": len(self._models),
            "default_model": self._default_model,
        }

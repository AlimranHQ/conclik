from typing import Dict, Any


class PromptManager:
    def __init__(self):
        self._prompts: Dict[str, Dict[str, Any]] = {}

    def create_prompt(self, name: str, template: str, metadata=None) -> None:
        self._prompts[name] = {
            "template": template,
            "metadata": metadata or {},
        }

    def get_prompt(self, name: str):
        return self._prompts.get(name)

    def update_prompt(self, name: str, template: str) -> None:
        if name in self._prompts:
            self._prompts[name]["template"] = template

    def remove_prompt(self, name: str) -> None:
        self._prompts.pop(name, None)

    def has_prompt(self, name: str) -> bool:
        return name in self._prompts

    def list_prompts(self):
        return dict(self._prompts)

    def status(self):
        return {
            "prompts": len(self._prompts),
        }

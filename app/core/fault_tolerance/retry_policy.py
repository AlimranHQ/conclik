from typing import Any, Dict


class RetryPolicy:
    def __init__(self, max_retries: int = 3):
        self.max_retries = max_retries

    def should_retry(self, attempts: int) -> bool:
        return attempts < self.max_retries

    def next_attempt(self, task: Dict[str, Any]) -> Dict[str, Any]:
        updated = dict(task)
        updated["attempts"] = updated.get("attempts", 0) + 1
        return updated

    def status(self) -> Dict[str, Any]:
        return {
            "max_retries": self.max_retries,
        }

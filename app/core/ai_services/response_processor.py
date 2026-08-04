from typing import Any, Dict


class ResponseProcessor:
    def __init__(self):
        self._processed = 0

    def process(self, response: Any, metadata=None) -> Dict[str, Any]:
        self._processed += 1

        return {
            "success": True,
            "data": response,
            "metadata": metadata or {},
        }

    def process_error(self, error: str) -> Dict[str, Any]:
        self._processed += 1

        return {
            "success": False,
            "error": error,
        }

    def count(self) -> int:
        return self._processed

    def status(self):
        return {
            "processed_responses": self._processed,
        }

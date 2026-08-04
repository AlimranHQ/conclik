from typing import Any, Dict


class RequestHandler:
    def __init__(self):
        self._requests_handled = 0

    def handle(self, method: str, path: str, payload=None) -> Dict[str, Any]:
        self._requests_handled += 1

        return {
            "success": True,
            "method": method.upper(),
            "path": path,
            "payload": payload,
        }

    def count(self) -> int:
        return self._requests_handled

    def status(self):
        return {
            "requests_handled": self._requests_handled,
        }

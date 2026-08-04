from typing import Callable, List


class MiddlewareManager:
    def __init__(self):
        self._middlewares: List[Callable] = []

    def add_middleware(self, middleware: Callable) -> None:
        self._middlewares.append(middleware)

    def remove_middleware(self, middleware: Callable) -> None:
        if middleware in self._middlewares:
            self._middlewares.remove(middleware)

    def has_middleware(self, middleware: Callable) -> bool:
        return middleware in self._middlewares

    def list_middlewares(self):
        return list(self._middlewares)

    def execute(self, request):
        result = request
        for middleware in self._middlewares:
            result = middleware(result)
        return result

    def status(self):
        return {
            "middlewares": len(self._middlewares),
        }

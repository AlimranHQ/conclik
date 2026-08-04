from typing import Dict, Any


class RouteManager:
    def __init__(self):
        self._routes: Dict[str, Dict[str, Any]] = {}

    def register_route(self, path: str, config: Dict[str, Any]) -> None:
        self._routes[path] = dict(config)

    def get_route(self, path: str):
        return self._routes.get(path)

    def has_route(self, path: str) -> bool:
        return path in self._routes

    def remove_route(self, path: str) -> None:
        self._routes.pop(path, None)

    def list_routes(self):
        return dict(self._routes)

    def status(self):
        return {
            "routes": len(self._routes),
        }

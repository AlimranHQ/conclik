from typing import Dict, Any


class NetworkRouter:
    def __init__(self):
        self._routes: Dict[str, Dict[str, Any]] = {}

    def add_route(self, destination: str, route: Dict[str, Any]) -> None:
        self._routes[destination] = dict(route)

    def remove_route(self, destination: str) -> None:
        self._routes.pop(destination, None)

    def get_route(self, destination: str):
        return self._routes.get(destination)

    def has_route(self, destination: str) -> bool:
        return destination in self._routes

    def list_routes(self):
        return dict(self._routes)

    def status(self):
        return {
            "routes": len(self._routes),
        }

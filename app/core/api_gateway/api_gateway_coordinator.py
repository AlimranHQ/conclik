from app.core.api_gateway.request_handler import RequestHandler
from app.core.api_gateway.route_manager import RouteManager
from app.core.api_gateway.middleware_manager import MiddlewareManager
from app.core.api_gateway.api_policy import APIPolicy


class APIGatewayCoordinator:
    def __init__(self):
        self.request_handler = RequestHandler()
        self.route_manager = RouteManager()
        self.middleware_manager = MiddlewareManager()
        self.api_policy = APIPolicy()

    def status(self):
        return {
            "request_handler": self.request_handler.status(),
            "route_manager": self.route_manager.status(),
            "middleware_manager": self.middleware_manager.status(),
            "api_policy": self.api_policy.status(),
        }

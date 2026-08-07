from app.core.api_gateway.core.api_gateway_core import APIGatewayCore
from app.core.api_gateway.router.request_router import RequestRouter
from app.core.api_gateway.auth.authentication_middleware import AuthenticationMiddleware
from app.core.api_gateway.rate_limit.rate_limiter import RateLimiter
from app.core.api_gateway.response.response_formatter import ResponseFormatter


class APIGatewayOrchestrator:

    def __init__(self):
        self.core = APIGatewayCore()
        self.router = RequestRouter()
        self.auth = AuthenticationMiddleware()
        self.limiter = RateLimiter()
        self.formatter = ResponseFormatter()

    def handle(self, endpoint, method, token, user):

        core = self.core.handle(endpoint, method)
        auth = self.auth.authenticate(token)
        rate = self.limiter.check(user)
        route = self.router.route(endpoint)

        response = self.formatter.format({
            "core": core,
            "route": route
        })

        return {
            "status": "api_gateway_ready",
            "core": core,
            "authentication": auth,
            "rate_limit": rate,
            "route": route,
            "response": response
        }

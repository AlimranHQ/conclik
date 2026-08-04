from app.core.api_gateway.api_gateway_coordinator import APIGatewayCoordinator


def test_api_gateway_coordinator():
    gateway = APIGatewayCoordinator()

    gateway.route_manager.register_route(
        "/api/v1/chat",
        {
            "method": "POST"
        }
    )

    gateway.api_policy.add_policy(
        "auth",
        {
            "enabled": True
        }
    )

    response = gateway.request_handler.handle(
        "POST",
        "/api/v1/chat",
        {
            "message": "Hello"
        }
    )

    assert response["success"] is True
    assert response["path"] == "/api/v1/chat"

    status = gateway.status()

    assert status["request_handler"]["requests_handled"] == 1
    assert status["route_manager"]["routes"] == 1
    assert status["api_policy"]["policies"] == 1
    assert status["middleware_manager"]["middlewares"] == 0

    print("PASS | API Gateway Coordinator")


if __name__ == "__main__":
    test_api_gateway_coordinator()

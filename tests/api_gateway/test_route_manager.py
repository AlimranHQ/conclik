from app.core.api_gateway.route_manager import RouteManager


def test_route_manager():
    manager = RouteManager()

    manager.register_route(
        "/api/v1/chat",
        {
            "method": "POST",
            "handler": "chat_handler"
        }
    )

    manager.register_route(
        "/api/v1/status",
        {
            "method": "GET",
            "handler": "status_handler"
        }
    )

    assert manager.has_route("/api/v1/chat") is True

    route = manager.get_route("/api/v1/chat")

    assert route["method"] == "POST"
    assert route["handler"] == "chat_handler"

    assert manager.get_route("/unknown") is None

    manager.remove_route("/api/v1/status")

    assert manager.has_route("/api/v1/status") is False

    status = manager.status()

    assert status["routes"] == 1

    print("PASS | Route Manager")


if __name__ == "__main__":
    test_route_manager()

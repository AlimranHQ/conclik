from app.core.api_gateway.request_handler import RequestHandler


def test_request_handler():
    handler = RequestHandler()

    result = handler.handle(
        "post",
        "/api/v1/chat",
        {
            "message": "Hello Conclik"
        }
    )

    assert result["success"] is True
    assert result["method"] == "POST"
    assert result["path"] == "/api/v1/chat"
    assert result["payload"]["message"] == "Hello Conclik"

    assert handler.count() == 1

    status = handler.status()

    assert status["requests_handled"] == 1

    print("PASS | Request Handler")


if __name__ == "__main__":
    test_request_handler()

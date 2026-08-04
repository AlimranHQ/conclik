from app.core.api_gateway.middleware_manager import MiddlewareManager


def middleware_one(request):
    request["step1"] = True
    return request


def middleware_two(request):
    request["step2"] = True
    return request


def test_middleware_manager():
    manager = MiddlewareManager()

    manager.add_middleware(middleware_one)
    manager.add_middleware(middleware_two)

    assert manager.has_middleware(middleware_one) is True
    assert manager.has_middleware(middleware_two) is True

    request = {"message": "hello"}

    result = manager.execute(request)

    assert result["step1"] is True
    assert result["step2"] is True

    manager.remove_middleware(middleware_two)

    assert manager.has_middleware(middleware_two) is False

    status = manager.status()

    assert status["middlewares"] == 1

    print("PASS | Middleware Manager")


if __name__ == "__main__":
    test_middleware_manager()

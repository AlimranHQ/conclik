from app.core.ai_services.model_router import ModelRouter


def test_model_router():
    router = ModelRouter()

    router.register_model(
        "gpt-4",
        {
            "provider": "openai",
            "type": "chat"
        }
    )

    router.register_model(
        "claude-3",
        {
            "provider": "anthropic",
            "type": "chat"
        }
    )

    assert router.get_model(
        "gpt-4"
    )["provider"] == "openai"

    assert router.get_model(
        "claude-3"
    )["type"] == "chat"

    router.set_default_model(
        "gpt-4"
    )

    default = router.get_default_model()

    assert default["provider"] == "openai"

    assert router.get_model(
        "unknown_model"
    ) is None

    router.remove_model(
        "claude-3"
    )

    assert router.get_model(
        "claude-3"
    ) is None

    status = router.status()

    assert status["models"] == 1
    assert status["default_model"] == "gpt-4"

    print("PASS | Model Router")


if __name__ == "__main__":
    test_model_router()

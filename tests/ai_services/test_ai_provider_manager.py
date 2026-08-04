from app.core.ai_services.ai_provider_manager import AIProviderManager


def test_ai_provider_manager():
    manager = AIProviderManager()

    manager.register_provider(
        "openai",
        {
            "model": "gpt",
            "status": "active"
        }
    )

    manager.register_provider(
        "anthropic",
        {
            "model": "claude",
            "status": "active"
        }
    )

    assert manager.has_provider(
        "openai"
    ) is True

    provider = manager.get_provider(
        "openai"
    )

    assert provider["model"] == "gpt"
    assert provider["status"] == "active"

    assert manager.get_provider(
        "unknown_provider"
    ) is None

    manager.remove_provider(
        "anthropic"
    )

    assert manager.has_provider(
        "anthropic"
    ) is False

    status = manager.status()

    assert status["providers"] == 1

    print("PASS | AI Provider Manager")


if __name__ == "__main__":
    test_ai_provider_manager()

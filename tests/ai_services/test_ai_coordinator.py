from app.core.ai_services.ai_coordinator import AICoordinator


def test_ai_coordinator():
    ai = AICoordinator()

    ai.register_provider(
        "openai",
        {
            "status": "active"
        }
    )

    ai.register_model(
        "gpt-4",
        {
            "provider": "openai"
        }
    )

    ai.create_prompt(
        "summary",
        "Summarize: {text}"
    )

    response = ai.process_response(
        {
            "result": "summary generated"
        },
        {
            "model": "gpt-4"
        }
    )

    assert response["success"] is True
    assert response["data"]["result"] == "summary generated"
    assert response["metadata"]["model"] == "gpt-4"

    status = ai.status()

    assert status["providers"]["providers"] == 1
    assert status["models"]["models"] == 1
    assert status["prompts"]["prompts"] == 1
    assert status["responses"]["processed_responses"] == 1

    print("PASS | AI Coordinator")


if __name__ == "__main__":
    test_ai_coordinator()

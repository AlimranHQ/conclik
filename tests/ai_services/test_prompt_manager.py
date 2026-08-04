from app.core.ai_services.prompt_manager import PromptManager


def test_prompt_manager():
    manager = PromptManager()

    manager.create_prompt(
        "content_analysis",
        "Analyze this content: {content}",
        {
            "type": "analysis"
        }
    )

    manager.create_prompt(
        "title_generation",
        "Generate a title for: {content}"
    )

    assert manager.has_prompt(
        "content_analysis"
    ) is True

    prompt = manager.get_prompt(
        "content_analysis"
    )

    assert prompt["template"] == "Analyze this content: {content}"
    assert prompt["metadata"]["type"] == "analysis"

    manager.update_prompt(
        "title_generation",
        "Create a viral title: {content}"
    )

    updated = manager.get_prompt(
        "title_generation"
    )

    assert updated["template"] == "Create a viral title: {content}"

    assert manager.get_prompt(
        "unknown_prompt"
    ) is None

    manager.remove_prompt(
        "content_analysis"
    )

    assert manager.has_prompt(
        "content_analysis"
    ) is False

    status = manager.status()

    assert status["prompts"] == 1

    print("PASS | Prompt Manager")


if __name__ == "__main__":
    test_prompt_manager()

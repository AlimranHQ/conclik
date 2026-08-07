from app.core.assistant.orchestrator.assistant_orchestrator import AssistantOrchestrator

assistant = AssistantOrchestrator()

result = assistant.run(
    "Show Enterprise AI weekly report"
)

print(result)

assert result["status"] == "assistant_ready"
assert result["assistant"]["success"] is True

print("PASS | Assistant Orchestrator")

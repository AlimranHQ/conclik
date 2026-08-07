from app.core.multi_agent.coordinator.coordinator_agent import CoordinatorAgent

agent = CoordinatorAgent()

result = agent.assign(
    "Analyze Enterprise AI Report",
    "KnowledgeAgent"
)

print(result)

assert result["status"] == "task_assigned"
assert result["assigned_to"] == "KnowledgeAgent"
assert result["success"] is True

print("PASS | Coordinator Agent")

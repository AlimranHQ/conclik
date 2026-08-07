from app.core.multi_agent.registry.agent_registry import AgentRegistry

registry = AgentRegistry()

registry.register(
    "Coordinator",
    "orchestrator"
)

registry.register(
    "KnowledgeAgent",
    "knowledge"
)

result = registry.list_agents()

print(result)

assert result["status"] == "registry_ready"
assert result["count"] == 2

print("PASS | Agent Registry Foundation")

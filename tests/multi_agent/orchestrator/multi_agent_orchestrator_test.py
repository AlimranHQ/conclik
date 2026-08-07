from app.core.multi_agent.orchestrator.multi_agent_orchestrator import MultiAgentOrchestrator

engine = MultiAgentOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "multi_agent_ready"
assert result["execution"]["success"] is True

print("PASS | Multi-Agent Orchestrator")

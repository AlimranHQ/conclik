from app.core.multi_agent.bus.agent_communication_bus import AgentCommunicationBus

bus = AgentCommunicationBus()

result = bus.send(
    "Coordinator",
    "KnowledgeAgent",
    "Analyze Enterprise AI Report"
)

print(result)

assert result["status"] == "message_delivered"
assert result["delivered"] is True
assert result["target"] == "KnowledgeAgent"

print("PASS | Agent Communication Bus")

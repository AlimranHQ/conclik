from app.core.cognitive_intelligence.monitoring.cognitive_state_monitor import CognitiveStateMonitor

monitor = CognitiveStateMonitor()

monitor.update(
    "EnterpriseCognitiveIntelligence",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "cognitive_states_available"
assert result["states"][0]["healthy"] is True

print("PASS | Cognitive State Monitor Foundation")

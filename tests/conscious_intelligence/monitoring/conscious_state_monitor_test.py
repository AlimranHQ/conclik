from app.core.conscious_intelligence.monitoring.conscious_state_monitor import ConsciousStateMonitor

monitor = ConsciousStateMonitor()

monitor.update(
    "EnterpriseConsciousIntelligence",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "conscious_states_available"
assert result["states"][0]["aware"] is True

print("PASS | Conscious State Monitor Foundation")

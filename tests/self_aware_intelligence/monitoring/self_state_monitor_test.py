from app.core.self_aware_intelligence.monitoring.self_state_monitor import SelfStateMonitor

monitor = SelfStateMonitor()

monitor.update(
    "EnterpriseSelfAwareIntelligence",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "self_states_available"
assert result["states"][0]["self_aware"] is True

print("PASS | Self State Monitor Foundation")

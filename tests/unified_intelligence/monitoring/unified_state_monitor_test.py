from app.core.unified_intelligence.monitoring.unified_state_monitor import UnifiedStateMonitor

monitor = UnifiedStateMonitor()

monitor.update(
    "EnterpriseUnifiedIntelligence",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "unified_states_available"
assert result["states"][0]["healthy"] is True

print("PASS | Unified State Monitor Foundation")

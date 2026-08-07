from app.core.meta_intelligence.monitoring.meta_state_monitor import MetaStateMonitor

monitor = MetaStateMonitor()

monitor.update(
    "EnterpriseMetaIntelligence",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "meta_states_available"
assert result["states"][0]["healthy"] is True

print("PASS | Meta State Monitor Foundation")

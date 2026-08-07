from app.core.general_intelligence.monitoring.general_intelligence_state_monitor import GeneralIntelligenceStateMonitor

monitor = GeneralIntelligenceStateMonitor()

monitor.update(
    "EnterpriseAGICore",
    "active"
)

result = monitor.list_states()

print(result)

assert result["status"] == "general_intelligence_states_available"
assert result["states"][0]["healthy"] is True

print("PASS | General Intelligence State Monitor Foundation")

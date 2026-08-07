from app.core.autonomous_intelligence.monitoring.autonomy_state_monitor import AutonomyStateMonitor

monitor = AutonomyStateMonitor()

monitor.update(
    "EnterpriseDecisionAutonomy",
    "completed"
)

result = monitor.list_states()

print(result)

assert result["status"] == "autonomy_states_available"
assert result["states"][0]["successful"] is True

print("PASS | Autonomy State Monitor Foundation")

from app.core.decision_intelligence.monitoring.decision_outcome_monitor import DecisionOutcomeMonitor

monitor = DecisionOutcomeMonitor()

monitor.record(
    "EnterpriseReportDecision",
    "approved"
)

result = monitor.list_outcomes()

print(result)

assert result["status"] == "decision_outcomes_available"
assert result["outcomes"][0]["successful"] is True

print("PASS | Decision Outcome Monitor Foundation")

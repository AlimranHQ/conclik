from app.core.decision_intelligence.registry.decision_registry import DecisionRegistry

registry = DecisionRegistry()

registry.register(
    "EnterpriseReportDecision",
    "ai_decision"
)

registry.register(
    "WorkflowOptimizationDecision",
    "runtime_decision"
)

result = registry.list_decisions()

print(result)

assert result["status"] == "decisions_available"
assert result["count"] == 2

print("PASS | Decision Registry Foundation")

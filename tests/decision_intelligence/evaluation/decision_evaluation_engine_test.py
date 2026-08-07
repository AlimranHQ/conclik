from app.core.decision_intelligence.evaluation.decision_evaluation_engine import DecisionEvaluationEngine

engine = DecisionEvaluationEngine()

engine.evaluate(
    "EnterpriseReportDecision",
    [
        "Accuracy",
        "Performance",
        "Business Impact"
    ]
)

result = engine.list_evaluations()

print(result)

assert result["status"] == "evaluations_available"
assert result["evaluations"][0]["evaluated"] is True

print("PASS | Decision Evaluation Engine Foundation")

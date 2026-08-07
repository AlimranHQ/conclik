from app.core.decision_validation.validator.decision_validation_engine import DecisionValidationEngine

engine = DecisionValidationEngine()

engine.validate(
    "EnterpriseAGIDecision",
    [
        "Goal Consistency",
        "Safety Check",
        "Performance Check",
        "Resource Check"
    ]
)

result = engine.list_validations()

print(result)

assert result["status"] == "decision_validations_available"
assert result["validations"][0]["validated"] is True

print("PASS | Decision Validation Engine Foundation")

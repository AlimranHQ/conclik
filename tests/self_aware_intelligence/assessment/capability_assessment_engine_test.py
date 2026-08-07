from app.core.self_aware_intelligence.assessment.capability_assessment_engine import CapabilityAssessmentEngine

engine = CapabilityAssessmentEngine()

engine.assess(
    "EnterpriseReasoningCapability",
    [
        "Accuracy",
        "Performance",
        "Adaptability"
    ]
)

result = engine.list_assessments()

print(result)

assert result["status"] == "capability_assessments_available"
assert result["assessments"][0]["assessed"] is True

print("PASS | Capability Assessment Engine Foundation")

from app.core.decision_pipeline.validated_decision_pipeline import ValidatedDecisionPipeline

engine = ValidatedDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "validated_decision_pipeline_ready"
assert result["validation"]["validation"]["validated"] is True

print("PASS | Validated Decision Pipeline")

from app.core.decision_pipeline.enterprise_decision_pipeline import EnterpriseDecisionPipeline

pipeline = EnterpriseDecisionPipeline()

result = pipeline.run()

print(result)

assert result["status"] == "enterprise_decision_pipeline_ready"
assert result["count"] == 3
assert result["executions"][0]["status"] == "completed"

print("PASS | Enterprise Decision Pipeline Foundation")

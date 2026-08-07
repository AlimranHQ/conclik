from app.core.decision_pipeline.predictive_decision_pipeline import PredictiveDecisionPipeline

engine = PredictiveDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "predictive_decision_pipeline_ready"
assert result["simulation"]["status"] == "predictive_simulation_completed"

print("PASS | Predictive Decision Pipeline Integration")

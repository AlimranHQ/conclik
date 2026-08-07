from app.core.decision_pipeline.adaptive_decision_pipeline import AdaptiveDecisionPipeline

engine = AdaptiveDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "adaptive_decision_pipeline_ready"
assert result["replanning"]["replan"]["replanned"] is True

print("PASS | Adaptive Decision Pipeline Integration")

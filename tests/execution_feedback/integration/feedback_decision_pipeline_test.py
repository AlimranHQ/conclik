from app.core.decision_pipeline.feedback_decision_pipeline import FeedbackDecisionPipeline

engine = FeedbackDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "feedback_decision_pipeline_ready"
assert result["feedback"]["count"] == 3
assert result["feedback"]["history"][0]["success"] is True

print("PASS | Feedback Decision Pipeline Integration")

from app.core.execution_feedback.execution_feedback_engine import ExecutionFeedbackEngine

engine = ExecutionFeedbackEngine()

engine.record_feedback(
    "EnterpriseAGIDecision",
    "Analyze Context",
    "completed"
)

result = engine.get_feedback_history()

print(result)

assert result["status"] == "execution_feedback_available"
assert result["history"][0]["success"] is True
assert result["history"][0]["score"] == 100

print("PASS | Execution Feedback Engine Foundation")

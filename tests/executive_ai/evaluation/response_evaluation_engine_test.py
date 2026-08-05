from app.core.executive_ai.evaluation.response_evaluation_engine import ResponseEvaluationEngine


result = ResponseEvaluationEngine().evaluate()

print(result)

assert result["status"] == "evaluation_ready"

assert result["readiness_score"] == 100

print("PASS | Response Evaluation Engine")

from app.core.strategy_evaluation.evaluator.strategy_evaluation_engine import StrategyEvaluationEngine

engine = StrategyEvaluationEngine()

result = engine.evaluate("EnterpriseAGIDecision")

print(result)

assert result["status"] == "strategy_evaluation_completed"
assert result["evaluation"]["evaluated"] is True
assert result["evaluation"]["best_strategy"]["score"] == 96

print("PASS | Strategy Evaluation Engine Foundation")

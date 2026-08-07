from app.core.decision_pipeline.multi_strategy_decision_pipeline import MultiStrategyDecisionPipeline

engine = MultiStrategyDecisionPipeline()

result = engine.run()

print(result)

assert result["status"] == "multi_strategy_pipeline_ready"
assert result["evaluation"]["status"] == "strategy_evaluation_completed"

print("PASS | Multi Strategy Decision Pipeline Integration")

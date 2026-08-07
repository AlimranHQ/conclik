from app.core.decision_pipeline.predictive_decision_pipeline import PredictiveDecisionPipeline
from app.core.strategy_evaluation.evaluator.strategy_evaluation_engine import StrategyEvaluationEngine


class MultiStrategyDecisionPipeline:

    def __init__(self):
        self.pipeline = PredictiveDecisionPipeline()
        self.evaluator = StrategyEvaluationEngine()

    def run(self):

        result = self.pipeline.run()

        goal = result["simulation"]["simulation"]["goal"]

        evaluation = self.evaluator.evaluate(goal)

        return {
            "status": "multi_strategy_pipeline_ready",
            "pipeline": result,
            "evaluation": evaluation
        }

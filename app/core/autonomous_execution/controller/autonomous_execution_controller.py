from app.core.decision_pipeline.multi_strategy_decision_pipeline import MultiStrategyDecisionPipeline


class AutonomousExecutionController:

    def __init__(self):
        self.pipeline = MultiStrategyDecisionPipeline()

    def execute(self):

        result = self.pipeline.run()

        best_strategy = result["evaluation"]["evaluation"]["best_strategy"]

        execution = {
            "strategy": best_strategy["name"],
            "score": best_strategy["score"],
            "state": "autonomous_execution_started",
            "autonomous": True
        }

        return {
            "status": "autonomous_execution_ready",
            "pipeline": result,
            "execution": execution
        }

class StrategyEvaluationEngine:

    def __init__(self):
        self.evaluations = []


    def evaluate(self, strategy, criteria):

        evaluation = {
            "strategy": strategy,
            "criteria": criteria,
            "evaluated": True
        }

        self.evaluations.append(evaluation)

        return {
            "status": "strategy_evaluated",
            "evaluation": evaluation,
            "count": len(self.evaluations)
        }


    def list_evaluations(self):

        return {
            "status": "strategy_evaluations_available",
            "evaluations": self.evaluations,
            "count": len(self.evaluations)
        }

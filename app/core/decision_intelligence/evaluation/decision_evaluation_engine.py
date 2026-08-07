class DecisionEvaluationEngine:

    def __init__(self):
        self.evaluations = []


    def evaluate(self, decision, criteria):

        evaluation = {
            "decision": decision,
            "criteria": criteria,
            "evaluated": True
        }

        self.evaluations.append(evaluation)

        return {
            "status": "decision_evaluated",
            "evaluation": evaluation,
            "count": len(self.evaluations)
        }


    def list_evaluations(self):

        return {
            "status": "evaluations_available",
            "evaluations": self.evaluations,
            "count": len(self.evaluations)
        }

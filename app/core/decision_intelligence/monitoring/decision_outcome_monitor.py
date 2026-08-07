class DecisionOutcomeMonitor:

    def __init__(self):
        self.outcomes = []


    def record(self, decision, outcome):

        result = {
            "decision": decision,
            "outcome": outcome,
            "successful": outcome == "approved"
        }

        self.outcomes.append(result)

        return {
            "status": "decision_outcome_recorded",
            "outcome": result,
            "count": len(self.outcomes)
        }


    def list_outcomes(self):

        return {
            "status": "decision_outcomes_available",
            "outcomes": self.outcomes,
            "count": len(self.outcomes)
        }

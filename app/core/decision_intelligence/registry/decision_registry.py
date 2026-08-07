class DecisionRegistry:

    def __init__(self):
        self.decisions = {}


    def register(self, name, decision_type):

        self.decisions[name] = {
            "type": decision_type,
            "active": True
        }

        return {
            "status": "decision_registered",
            "decision": name,
            "type": decision_type,
            "count": len(self.decisions)
        }


    def list_decisions(self):

        return {
            "status": "decisions_available",
            "decisions": self.decisions,
            "count": len(self.decisions)
        }

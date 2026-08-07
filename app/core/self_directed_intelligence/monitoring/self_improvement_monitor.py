class SelfImprovementMonitor:

    def __init__(self):
        self.improvements = []


    def update(self, capability, state):

        improvement = {
            "capability": capability,
            "state": state,
            "improved": state == "optimized"
        }

        self.improvements.append(improvement)

        return {
            "status": "self_improvement_updated",
            "improvement": improvement,
            "count": len(self.improvements)
        }


    def list_improvements(self):

        return {
            "status": "self_improvements_available",
            "improvements": self.improvements,
            "count": len(self.improvements)
        }

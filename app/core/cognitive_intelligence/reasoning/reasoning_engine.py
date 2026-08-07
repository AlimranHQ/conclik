class ReasoningEngine:

    def __init__(self):
        self.reasonings = []


    def reason(self, context, objective):

        reasoning = {
            "context": context,
            "objective": objective,
            "reasoned": True
        }

        self.reasonings.append(reasoning)

        return {
            "status": "reasoning_completed",
            "reasoning": reasoning,
            "count": len(self.reasonings)
        }


    def list_reasonings(self):

        return {
            "status": "reasonings_available",
            "reasonings": self.reasonings,
            "count": len(self.reasonings)
        }

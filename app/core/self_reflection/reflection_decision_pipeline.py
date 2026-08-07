class ReflectionDecisionPipeline:

    async def evaluate(self, knowledge):

        decision = {
            "status": "decision_ready",
            "decision": {
                "action": knowledge.get(
                    "recommended_action",
                    "keep_strategy"
                ),
                "priority": "high",
                "confidence": knowledge.get(
                    "confidence",
                    1.0
                ),
                "reason": knowledge.get(
                    "insight",
                    "No insight available."
                )
            }
        }

        return decision

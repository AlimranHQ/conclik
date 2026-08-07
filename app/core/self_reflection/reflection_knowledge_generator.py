class ReflectionKnowledgeGenerator:

    async def generate(self, reflection):

        score = reflection.get("score", 100)

        knowledge = {
            "status": "knowledge_generated",
            "knowledge": {
                "score": score,
                "confidence": 0.98,
                "insight": "Execution strategy is effective.",
                "recommended_action": "keep_strategy"
            }
        }

        return knowledge

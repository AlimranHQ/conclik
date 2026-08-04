from app.core.kernel.base_engine import BaseEngine


class LearningEngine(BaseEngine):

    async def learn(self, reflection):

        score = 0

        if isinstance(reflection, dict):
            value = reflection.get("reflection")

            if isinstance(value, dict):
                score = value.get("score", 0)
            elif isinstance(value, (int, float)):
                score = value
            else:
                score = reflection.get("score", 0)

        if score >= 90:
            action = "keep_strategy"
        elif score >= 70:
            action = "minor_improvement"
        else:
            action = "major_improvement"

        return {
            "status": "learning_ready",
            "score": score,
            "action": action,
            "memory_update": True,
        }

    async def run(self, reflection):
        return await self.learn(reflection)


learning_engine = LearningEngine()

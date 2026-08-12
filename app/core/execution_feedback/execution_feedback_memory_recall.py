from app.core.persistent_learning_memory.persistent_learning_memory import (
    PersistentLearningMemory,
)


class ExecutionFeedbackMemoryRecall:

    def __init__(self, memory=None):
        self.memory = memory or PersistentLearningMemory()

    async def run(self, goal):
        memories = self.memory.recall()["memories"]

        matching = [
            memory
            for memory in reversed(memories)
            if memory.get("goal") == goal
        ]

        if not matching:
            return {
                "status": "execution_feedback_memory_recall_completed",
                "memory_recall": {
                    "score": 0,
                    "signal": "memory_not_found",
                    "recommendation": "create_new_experience",
                    "experience": None,
                    "count": 0,
                },
            }

        experience = matching[0]
        score = min(100, experience.get("score", 0))

        if score >= 90:
            signal = "strong_memory"
            recommendation = "reuse_successful_experience"
        elif score >= 75:
            signal = "positive_memory"
            recommendation = "reuse_with_monitoring"
        elif score >= 50:
            signal = "neutral_memory"
            recommendation = "evaluate_before_reuse"
        else:
            signal = "weak_memory"
            recommendation = "avoid_previous_strategy"

        return {
            "status": "execution_feedback_memory_recall_completed",
            "memory_recall": {
                "score": score,
                "signal": signal,
                "recommendation": recommendation,
                "experience": experience,
                "count": len(matching),
            },
        }

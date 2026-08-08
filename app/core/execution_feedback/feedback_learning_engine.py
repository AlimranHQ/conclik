class FeedbackLearningEngine:

    async def learn(
        self,
        feedback,
        history,
    ):
        feedback_score = feedback.get(
            "score",
            0,
        )

        previous_score = history.get(
            "previous_score",
            0,
        )

        improvement = round(
            feedback_score - previous_score,
            2,
        )

        learning_score = round(
            feedback_score
            + max(improvement, 0) * 0.16,
            2,
        )

        if learning_score >= 90:
            signal = "strong_learning"
            action = "reinforce_learning"
        elif learning_score >= 75:
            signal = "positive_learning"
            action = "optimize_learning"
        else:
            signal = "weak_learning"
            action = "rework_learning"

        return {
            "status": "feedback_learning_completed",
            "learning": {
                "score": learning_score,
                "signal": signal,
                "action": action,
                "feedback_score": feedback_score,
                "previous_score": previous_score,
                "improvement": improvement,
            },
        }

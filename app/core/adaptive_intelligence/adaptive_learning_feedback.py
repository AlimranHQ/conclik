class AdaptiveLearningFeedback:

    async def generate(self, learning, adaptation, strategy):

        learning_score = learning.get("score", 0)
        adaptation_score = adaptation.get("score", 0)
        strategy_score = strategy.get(
            "evolved_score",
            strategy.get("score", 0),
        )

        feedback_score = round(
            (
                learning_score * 0.4
                + adaptation_score * 0.3
                + strategy_score * 0.3
            ),
            2,
        )

        if feedback_score >= 90:
            signal = "strong_positive"
            action = "reinforce_strategy"

        elif feedback_score >= 75:
            signal = "positive"
            action = "continue_adaptation"

        elif feedback_score >= 50:
            signal = "neutral"
            action = "monitor_learning"

        else:
            signal = "negative"
            action = "reassess_strategy"

        return {
            "status": "learning_feedback_generated",
            "feedback": {
                "score": feedback_score,
                "signal": signal,
                "action": action,
                "sources": {
                    "learning": learning_score,
                    "adaptation": adaptation_score,
                    "strategy": strategy_score,
                },
            },
        }

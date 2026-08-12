class ExecutionFeedbackEngine:

    async def analyze(self, current, historical):
        current_score = current.get("score", 0)
        historical_score = historical.get("score", 0)

        feedback_score = round(
            (current_score + historical_score) / 2,
            2,
        )

        if feedback_score >= 95:
            signal = "very_strong_positive"
            recommendation = "reinforce_strategy"
        elif feedback_score >= 90:
            signal = "strong_positive"
            recommendation = "reinforce_strategy"
        elif feedback_score >= 80:
            signal = "positive"
            recommendation = "maintain_strategy"
        elif feedback_score >= 70:
            signal = "neutral"
            recommendation = "monitor_strategy"
        else:
            signal = "negative"
            recommendation = "improve_strategy"

        return {
            "status": "execution_feedback_analyzed",
            "feedback": {
                "score": feedback_score,
                "signal": signal,
                "recommendation": recommendation,
            },
        }

class ExecutionFeedbackEngine:

    async def analyze(
        self,
        execution,
        outcome,
    ):
        execution_score = execution.get(
            "score",
            0,
        )

        outcome_score = outcome.get(
            "score",
            0,
        )

        feedback_score = round(
            execution_score * 0.50
            + outcome_score * 0.50,
            2,
        )

        if feedback_score >= 90:
            signal = "strong_positive"
            recommendation = "reinforce_strategy"
        elif feedback_score >= 75:
            signal = "positive"
            recommendation = "optimize_strategy"
        else:
            signal = "negative"
            recommendation = "rework_strategy"

        return {
            "status": "execution_feedback_analyzed",
            "feedback": {
                "score": feedback_score,
                "signal": signal,
                "recommendation": recommendation,
                "execution_score": execution_score,
                "outcome_score": outcome_score,
            },
        }

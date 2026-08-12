class ExecutionFeedbackEngine:
    def __init__(self):
        self.feedback_history = []

    def record_feedback(self, goal, task, result):
        feedback = {
            "goal": goal,
            "task": task,
            "result": result,
            "success": result == "completed",
            "score": 100 if result == "completed" else 0,
        }

        self.feedback_history.append(feedback)

        return {
            "status": "execution_feedback_recorded",
            "feedback": feedback,
            "count": len(self.feedback_history),
        }

    def get_feedback_history(self):
        return {
            "status": "execution_feedback_available",
            "history": self.feedback_history,
            "count": len(self.feedback_history),
        }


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

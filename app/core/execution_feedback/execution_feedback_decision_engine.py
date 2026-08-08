class ExecutionFeedbackDecisionEngine:

    async def decide(
        self,
        feedback,
        learning,
        optimization,
    ):
        feedback_score = feedback.get("score", 0)
        learning_score = learning.get("score", 0)
        optimization_score = optimization.get("score", 0)

        decision_score = round(
            feedback_score * 0.30
            + learning_score * 0.30
            + optimization_score * 0.40,
            2,
        )

        strategy = optimization.get(
            "selected_strategy",
            {},
        )

        if decision_score >= 90:
            action = "reinforce_execution_strategy"
            priority = "high"
        elif decision_score >= 75:
            action = "optimize_execution_strategy"
            priority = "medium"
        else:
            action = "rework_execution_strategy"
            priority = "critical"

        return {
            "status": "execution_feedback_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "priority": priority,
                "feedback_score": feedback_score,
                "learning_score": learning_score,
                "optimization_score": optimization_score,
                "strategy": strategy,
            },
        }

class ExecutionFeedbackDecisionEngine:

    async def decide(self, context):
        feedback_score = context.get("feedback_score", 0)
        pattern_score = context.get("pattern_score", 0)
        strategy_score = context.get("strategy_score", 0)
        selected_strategy = context.get(
            "selected_strategy",
            "",
        )
        priority = context.get(
            "priority",
            "high",
        )

        decision_score = round(
            (
                feedback_score
                + pattern_score
                + strategy_score
            ) / 3,
            2,
        )

        if decision_score >= 90:
            action = "deploy_feedback_strategy"
            status = "feedback_strategy_authorized"
            priority = "low"
        elif decision_score >= 80:
            action = "optimize_feedback_strategy"
            status = "feedback_strategy_optimization_required"
            priority = "medium"
        else:
            action = "rework_feedback_strategy"
            status = "feedback_strategy_review_required"
            priority = "high"

        return {
            "status": "execution_feedback_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "status": status,
                "priority": priority,
                "feedback_score": feedback_score,
                "pattern_score": pattern_score,
                "strategy_score": strategy_score,
                "selected_strategy": selected_strategy,
            },
        }

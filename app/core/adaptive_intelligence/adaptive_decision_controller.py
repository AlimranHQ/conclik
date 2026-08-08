class AdaptiveDecisionController:

    async def decide(
        self,
        adaptation,
        strategy,
        feedback,
    ):

        adaptation_score = adaptation.get("score", 0)
        strategy_score = strategy.get(
            "evolved_score",
            strategy.get("score", 0),
        )
        feedback_score = feedback.get("score", 0)

        decision_score = round(
            (
                adaptation_score * 0.35
                + strategy_score * 0.35
                + feedback_score * 0.30
            ),
            2,
        )

        feedback_action = feedback.get(
            "action",
            "monitor_learning",
        )

        if decision_score >= 90:
            action = "apply_adaptive_strategy"
            priority = "high"

        elif decision_score >= 75:
            action = "apply_guided_adaptation"
            priority = "medium"

        elif decision_score >= 50:
            action = "monitor_and_adjust"
            priority = "medium"

        else:
            action = "preserve_current_strategy"
            priority = "low"

        return {
            "status": "adaptive_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "priority": priority,
                "feedback_action": feedback_action,
                "strategy": strategy,
            },
        }

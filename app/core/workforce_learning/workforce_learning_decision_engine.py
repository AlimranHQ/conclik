class WorkforceLearningDecisionEngine:

    async def decide(self, learning, analysis, strategy):
        learning_score = learning.get("learning_score", 0)
        pattern_score = analysis.get("pattern_score", 0)
        priority = analysis.get("priority", "high")

        selected_strategy = strategy.get(
            "selected_strategy",
            {},
        )

        strategy_score = selected_strategy.get(
            "learning_score",
            0,
        )

        decision_score = round(
            (
                learning_score
                + pattern_score
                + strategy_score
            ) / 3,
            2,
        )

        if decision_score >= 95:
            action = "deploy_continuous_learning_strategy"
            status = "learning_authorized"
            decision_priority = "low"
        elif decision_score >= 85:
            action = "execute_guided_learning_strategy"
            status = "learning_monitored"
            decision_priority = "medium"
        else:
            action = "execute_intensive_learning_strategy"
            status = "learning_required"
            decision_priority = "high"

        return {
            "status": "workforce_learning_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "status": status,
                "priority": decision_priority,
                "learning_score": learning_score,
                "pattern_score": pattern_score,
                "strategy_score": strategy_score,
                "selected_strategy": selected_strategy.get(
                    "name"
                ),
                "source_priority": priority,
            },
        }

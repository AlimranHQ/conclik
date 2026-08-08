class StrategicExecutionDecisionEngine:

    async def decide(
        self,
        validation,
        strategy,
        risk,
    ):
        validation_score = validation.get(
            "score",
            0,
        )

        strategy_score = strategy.get(
            "score",
            0,
        )

        risk_score = risk.get(
            "score",
            100,
        )

        decision_score = round(
            validation_score * 0.50
            + strategy_score * 0.35
            + (100 - risk_score) * 0.15,
            2,
        )

        if decision_score >= 90:
            action = "authorize_strategic_execution"
            priority = "critical"
        elif decision_score >= 75:
            action = "conditional_execution"
            priority = "high"
        else:
            action = "defer_execution"
            priority = "low"

        return {
            "status": "strategic_execution_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "priority": priority,
                "validation_score": validation_score,
                "strategy_score": strategy_score,
                "risk_score": risk_score,
            },
        }

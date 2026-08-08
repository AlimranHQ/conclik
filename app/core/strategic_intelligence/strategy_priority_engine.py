class StrategyPriorityEngine:

    async def prioritize(
        self,
        optimization,
        opportunity,
        risk,
    ):

        optimization_score = optimization.get(
            "score",
            0,
        )

        opportunity_score = opportunity.get(
            "score",
            0,
        )

        risk_score = risk.get(
            "score",
            0,
        )

        priority_score = round(
            (
                optimization_score * 0.45
                + opportunity_score * 0.35
                + (100 - risk_score) * 0.20
            ),
            2,
        )

        if priority_score >= 90:
            priority = "critical"
            action = "execute_priority_strategy"

        elif priority_score >= 75:
            priority = "high"
            action = "advance_strategy"

        elif priority_score >= 50:
            priority = "medium"
            action = "review_strategy"

        else:
            priority = "low"
            action = "defer_strategy"

        return {
            "status": "strategy_priority_calculated",
            "priority": {
                "score": priority_score,
                "level": priority,
                "action": action,
                "optimization_score": optimization_score,
                "opportunity_score": opportunity_score,
                "risk_score": risk_score,
            },
        }

class OpportunityAnalyzer:

    async def analyze(self, strategy, foresight):

        strategy_score = strategy.get(
            "score",
            0,
        )

        foresight_score = foresight.get(
            "score",
            0,
        )

        opportunity_score = round(
            (strategy_score * 0.55)
            + (foresight_score * 0.45),
            2,
        )

        if opportunity_score >= 90:
            priority = "high"
            action = "capture_opportunity"

        elif opportunity_score >= 75:
            priority = "medium"
            action = "evaluate_opportunity"

        elif opportunity_score >= 50:
            priority = "low"
            action = "monitor_opportunity"

        else:
            priority = "minimal"
            action = "defer_opportunity"

        return {
            "status": "opportunity_analyzed",
            "opportunity": {
                "score": opportunity_score,
                "priority": priority,
                "action": action,
                "strategy_score": strategy_score,
                "foresight_score": foresight_score,
            },
        }

class AutonomousWorkforceStrategyEngine:

    async def select(self, context=None):
        context = context or {}

        readiness_score = float(context.get("readiness_score", 95.59))
        capacity_score = float(context.get("capacity_foundation_score", 95.75))

        strategies = [
            {
                "name": "strategy_beta",
                "base_score": 96.0,
            },
            {
                "name": "strategy_gamma",
                "base_score": 91.0,
            },
            {
                "name": "strategy_alpha",
                "base_score": 87.0,
            },
        ]

        for strategy in strategies:
            strategy["optimized_score"] = round(
                strategy["base_score"]
                + (readiness_score - 90.0) * 0.25
                + (capacity_score - 90.0) * 0.35,
                2,
            )

        strategies.sort(
            key=lambda item: item["optimized_score"],
            reverse=True,
        )

        selected = strategies[0]

        strategy_score = round(
            (
                selected["optimized_score"] * 0.60
                + capacity_score * 0.25
                + readiness_score * 0.15
            ),
            2,
        )

        if strategy_score >= 90:
            mode = "scalable_autonomous_workforce"
            recommendation = "deploy_selected_workforce_strategy"
        else:
            mode = "workforce_strategy_rework"
            recommendation = "rework_workforce_strategy"

        return {
            "status": "autonomous_workforce_strategy_selected",
            "strategy": {
                "selected_strategy": selected,
                "ranked_strategies": strategies,
                "strategy_count": len(strategies),
                "strategy_score": strategy_score,
                "mode": mode,
                "recommendation": recommendation,
            },
        }

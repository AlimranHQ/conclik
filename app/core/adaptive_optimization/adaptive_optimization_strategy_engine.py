class AdaptiveOptimizationStrategyEngine:

    async def select(self, context=None):

        context = context or {}

        gap = context.get("optimization_gap", 7.38)
        priority = context.get("priority", "high")

        strategies = [
            {
                "name": "strategy_beta",
                "base_score": 96.0,
            },
            {
                "name": "strategy_gamma",
                "base_score": 89.0,
            },
            {
                "name": "strategy_alpha",
                "base_score": 84.0,
            },
        ]

        if priority == "high":
            adjustment = round(gap * 0.50, 2)
            mode = "aggressive_optimization"
        elif priority == "medium":
            adjustment = round(gap * 0.35, 2)
            mode = "targeted_optimization"
        else:
            adjustment = round(gap * 0.20, 2)
            mode = "incremental_optimization"

        ranked = []

        for strategy in strategies:
            ranked.append({
                "name": strategy["name"],
                "base_score": strategy["base_score"],
                "optimized_score": round(
                    strategy["base_score"] + adjustment,
                    2,
                ),
            })

        ranked.sort(
            key=lambda item: item["optimized_score"],
            reverse=True,
        )

        selected = ranked[0]

        return {
            "status": "adaptive_optimization_strategy_selected",
            "strategy": {
                "selected_strategy": selected,
                "ranked_strategies": ranked,
                "strategy_count": len(ranked),
                "optimization_gap": gap,
                "priority": priority,
                "mode": mode,
            },
        }

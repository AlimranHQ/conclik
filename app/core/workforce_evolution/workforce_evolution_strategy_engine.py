class WorkforceEvolutionStrategyEngine:

    async def select(self, analysis):
        capability_score = analysis.get("capability_score", 0)
        weakest_capability = analysis.get(
            "weakest_capability",
            "performance",
        )
        priority = analysis.get("priority", "high")

        strategies = [
            {
                "name": "evolution_strategy_alpha",
                "base_score": 90.0,
                "focus": "capability_balancing",
            },
            {
                "name": "evolution_strategy_beta",
                "base_score": 95.0,
                "focus": "capability_advancement",
            },
            {
                "name": "evolution_strategy_gamma",
                "base_score": 92.0,
                "focus": "weak_capability_improvement",
            },
        ]

        for strategy in strategies:
            strategy["evolution_score"] = round(
                strategy["base_score"]
                + (capability_score * 0.02),
                2,
            )

        strategies.sort(
            key=lambda item: item["evolution_score"],
            reverse=True,
        )

        selected = strategies[0]

        if priority == "low":
            mode = "continuous_workforce_evolution"
            recommendation = "deploy_selected_evolution_strategy"
        elif priority == "medium":
            mode = "guided_workforce_evolution"
            recommendation = "strengthen_selected_evolution_strategy"
        else:
            mode = "intensive_workforce_evolution"
            recommendation = "rebuild_evolution_strategy"

        return {
            "status": "workforce_evolution_strategy_selected",
            "strategy": {
                "selected_strategy": selected,
                "ranked_strategies": strategies,
                "strategy_count": len(strategies),
                "capability_score": capability_score,
                "weakest_capability": weakest_capability,
                "priority": priority,
                "mode": mode,
                "recommendation": recommendation,
            },
        }

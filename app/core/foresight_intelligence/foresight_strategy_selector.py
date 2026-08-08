class ForesightStrategySelector:

    async def select(self, strategies, comparison):

        expected_score = comparison.get(
            "expected_score",
            0,
        )

        risk_gap = comparison.get(
            "risk_gap",
            0,
        )

        stability = comparison.get(
            "stability",
            "unknown",
        )

        ranked = []

        for strategy in strategies:

            base_score = strategy.get(
                "score",
                0,
            )

            foresight_bonus = expected_score * 0.05

            if stability == "very_stable":
                stability_bonus = 2
            elif stability == "stable":
                stability_bonus = 1
            elif stability == "moderate":
                stability_bonus = 0
            else:
                stability_bonus = -2

            risk_penalty = risk_gap * 0.02

            adjusted_score = round(
                base_score
                + foresight_bonus
                + stability_bonus
                - risk_penalty,
                2,
            )

            ranked.append(
                {
                    "name": strategy.get("name"),
                    "base_score": base_score,
                    "adjusted_score": adjusted_score,
                }
            )

        ranked.sort(
            key=lambda item: item["adjusted_score"],
            reverse=True,
        )

        selected = ranked[0] if ranked else None

        return {
            "status": "foresight_strategy_selected",
            "selected_strategy": selected,
            "ranked_strategies": ranked,
            "strategy_count": len(ranked),
            "preferred_scenario": comparison.get(
                "preferred_scenario"
            ),
            "stability": stability,
        }

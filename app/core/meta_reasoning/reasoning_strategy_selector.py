class ReasoningStrategySelector:

    async def select(self, strategies, quality):

        if not strategies:
            return {
                "status": "no_reasoning_strategies",
                "selected_strategy": None,
                "ranked_strategies": [],
            }

        quality_score = quality.get("score", 0)

        ranked = []

        for strategy in strategies:
            base_score = strategy.get("score", 0)

            adjusted_score = round(
                (base_score * 0.7)
                + (quality_score * 0.3),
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

        selected = ranked[0]

        return {
            "status": "reasoning_strategy_selected",
            "selected_strategy": selected,
            "ranked_strategies": ranked,
            "strategy_count": len(ranked),
        }

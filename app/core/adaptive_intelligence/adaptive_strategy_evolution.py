class AdaptiveStrategyEvolution:

    async def evolve(self, strategies, adaptation):

        if not strategies:
            return {
                "status": "no_strategies",
                "selected_strategy": None,
                "evolved_strategies": [],
            }

        adaptation_score = adaptation.get("score", 0)
        mode = adaptation.get(
            "mode",
            "stabilization",
        )

        evolved = []

        for strategy in strategies:

            base_score = strategy.get("score", 0)

            if mode == "continuous_adaptation":
                evolution_bonus = 5

            elif mode == "guided_adaptation":
                evolution_bonus = 3

            elif mode == "cautious_adaptation":
                evolution_bonus = 1

            else:
                evolution_bonus = 0

            evolved_score = round(
                min(
                    100,
                    base_score + evolution_bonus
                ),
                2,
            )

            evolved.append(
                {
                    "name": strategy.get("name"),
                    "base_score": base_score,
                    "evolved_score": evolved_score,
                    "adaptation_score": adaptation_score,
                }
            )

        evolved.sort(
            key=lambda item: item["evolved_score"],
            reverse=True,
        )

        return {
            "status": "strategy_evolved",
            "selected_strategy": evolved[0],
            "evolved_strategies": evolved,
            "strategy_count": len(evolved),
        }

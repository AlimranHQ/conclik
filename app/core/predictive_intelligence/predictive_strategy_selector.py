class PredictiveStrategySelector:

    async def select(self, strategies, prediction, risk):

        prediction_score = prediction.get("score", 0)
        risk_score = risk.get("risk_score", 0)

        ranked = []

        for strategy in strategies:

            base_score = strategy.get("score", 0)

            predictive_bonus = prediction_score * 0.05
            risk_penalty = risk_score * 0.05

            adjusted_score = round(
                base_score
                + predictive_bonus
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

        selected = ranked[0]

        return {
            "status": "predictive_strategy_selected",
            "selected_strategy": selected,
            "ranked_strategies": ranked,
            "strategy_count": len(ranked),
            "prediction_score": prediction_score,
            "risk_score": risk_score,
        }

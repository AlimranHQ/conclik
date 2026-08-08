class FeedbackStrategyOptimizer:

    async def optimize(
        self,
        feedback,
        learning,
        strategies,
    ):
        feedback_score = feedback.get(
            "score",
            0,
        )

        learning_score = learning.get(
            "score",
            0,
        )

        optimized_strategies = []

        for strategy in strategies:
            base_score = strategy.get(
                "score",
                0,
            )

            adjustment = round(
                (feedback_score - 90) * 0.20
                + (learning_score - 90) * 0.30,
                2,
            )

            optimized_score = round(
                base_score + adjustment,
                2,
            )

            optimized_strategies.append(
                {
                    "name": strategy["name"],
                    "base_score": base_score,
                    "optimized_score": optimized_score,
                }
            )

        optimized_strategies.sort(
            key=lambda x: x["optimized_score"],
            reverse=True,
        )

        selected_strategy = (
            optimized_strategies[0]
        )

        optimizer_score = round(
            feedback_score * 0.45
            + learning_score * 0.55,
            2,
        )

        if optimizer_score >= 90:
            recommendation = "reinforce_strategy"
        elif optimizer_score >= 75:
            recommendation = "optimize_strategy"
        else:
            recommendation = "rework_strategy"

        return {
            "status": "feedback_strategy_optimized",
            "optimization": {
                "score": optimizer_score,
                "recommendation": recommendation,
                "selected_strategy": selected_strategy,
                "ranked_strategies": optimized_strategies,
                "strategy_count": len(
                    optimized_strategies
                ),
            },
        }

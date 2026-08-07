class CognitiveOptimizationEngine:

    async def optimize(self, context):

        reflection = context.get("reflection", {})
        strategy = context.get("strategy", {})
        memory = context.get("memory", {})

        reflection_score = reflection.get("score", 0)
        strategy_score = strategy.get("score", 0)
        memory_confidence = memory.get("confidence", 0)

        optimization_score = round(
            (
                reflection_score
                + strategy_score
                + (memory_confidence * 100)
            ) / 3,
            2,
        )

        if optimization_score >= 90:
            recommendation = "optimize_incrementally"
        elif optimization_score >= 70:
            recommendation = "optimize_strategy"
        else:
            recommendation = "rebuild_strategy"

        return {
            "status": "optimization_completed",
            "optimization": {
                "score": optimization_score,
                "reflection_score": reflection_score,
                "strategy_score": strategy_score,
                "memory_confidence": memory_confidence,
                "recommendation": recommendation,
            },
        }

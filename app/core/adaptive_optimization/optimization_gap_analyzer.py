class OptimizationGapAnalyzer:

    async def analyze(self, context=None):

        context = context or {}

        optimized_score = context.get("optimized_score", 98.22)
        target_score = context.get("target_score", 105.60)

        gap = round(target_score - optimized_score, 2)

        if gap <= 0:
            priority = "complete"
            recommendation = "maintain_optimized_state"
        elif gap <= 2.0:
            priority = "low"
            recommendation = "continue_incremental_optimization"
        elif gap <= 5.0:
            priority = "medium"
            recommendation = "apply_targeted_optimization"
        else:
            priority = "high"
            recommendation = "strengthen_optimization_pipeline"

        return {
            "status": "optimization_gap_analyzed",
            "analysis": {
                "optimized_score": optimized_score,
                "target_score": target_score,
                "optimization_gap": gap,
                "priority": priority,
                "recommendation": recommendation,
            },
        }

class ExecutionPerformanceAnalyzer:

    async def analyze(self, context):
        performance = context.get("performance", {}).get("score", 0)
        optimization = context.get("optimization", {}).get("score", 0)
        coordination = context.get("coordination", {}).get("score", 0)

        performance_score = round(
            (performance + optimization + coordination) / 3,
            2,
        )

        performance_gap = round(
            100 - performance_score,
            2,
        )

        if performance_score >= 95:
            efficiency = "high"
            recommendation = "maintain_execution_efficiency"
        elif performance_score >= 90:
            efficiency = "stable"
            recommendation = "optimize_execution_performance"
        else:
            efficiency = "low"
            recommendation = "improve_execution_performance"

        return {
            "status": "execution_performance_analyzed",
            "analysis": {
                "performance_score": performance_score,
                "performance_gap": performance_gap,
                "efficiency": efficiency,
                "recommendation": recommendation,
                "execution_state": "execution_started",
            },
        }

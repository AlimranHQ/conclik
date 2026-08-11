class ExecutionHealthEvaluator:

    async def evaluate(self, context):
        monitoring_score = context.get("monitoring", {}).get("score", 0)
        performance_score = context.get("performance", {}).get("score", 0)
        deviation = context.get("deviation", {}).get("deviation", 0)

        health_score = round(
            (
                monitoring_score
                + performance_score
                + (100 - deviation)
            ) / 3,
            2,
        )

        if health_score >= 95:
            health = "excellent"
            recommendation = "maintain_execution_health"
        elif health_score >= 90:
            health = "stable"
            recommendation = "continue_execution_monitoring"
        elif health_score >= 80:
            health = "degraded"
            recommendation = "increase_execution_monitoring"
        else:
            health = "critical"
            recommendation = "trigger_execution_review"

        return {
            "status": "execution_health_evaluated",
            "health": {
                "health_score": health_score,
                "monitoring_score": monitoring_score,
                "performance_score": performance_score,
                "deviation": deviation,
                "health": health,
                "recommendation": recommendation,
                "execution_state": "execution_started",
            },
        }

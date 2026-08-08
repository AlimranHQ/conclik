class StrategicExecutionEngine:

    async def assess(
        self,
        priority,
        strategy,
    ):
        priority_score = priority.get(
            "score",
            0,
        )

        strategy_score = strategy.get(
            "score",
            0,
        )

        execution_readiness = round(
            (
                priority_score * 0.55
                + strategy_score * 0.45
            ),
            2,
        )

        if execution_readiness >= 90:
            readiness = "high"
            recommendation = (
                "proceed_with_strategic_execution"
            )
        elif execution_readiness >= 75:
            readiness = "moderate"
            recommendation = (
                "prepare_before_execution"
            )
        else:
            readiness = "low"
            recommendation = (
                "reassess_execution_strategy"
            )

        return {
            "status": "strategic_execution_assessed",
            "execution": {
                "readiness_score": execution_readiness,
                "readiness": readiness,
                "recommendation": recommendation,
                "priority_score": priority_score,
                "strategy_score": strategy_score,
            },
        }

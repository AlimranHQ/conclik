class WorkforceLearningEngine:

    async def learn(self, workforce):
        performance = workforce.get("performance_score", 0)
        reliability = workforce.get("reliability_score", 0)
        coordination = workforce.get("coordination_score", 0)
        optimization = workforce.get("optimization_score", 0)

        learning_score = round(
            (
                performance
                + reliability
                + coordination
                + optimization
            ) / 4,
            2,
        )

        if learning_score >= 90:
            mode = "continuous_workforce_learning"
            recommendation = "retain_learning_strategy"
        elif learning_score >= 75:
            mode = "guided_workforce_learning"
            recommendation = "strengthen_learning_pipeline"
        else:
            mode = "intensive_workforce_learning"
            recommendation = "rebuild_learning_strategy"

        return {
            "status": "workforce_learning_completed",
            "learning": {
                "learning_score": learning_score,
                "performance_score": performance,
                "reliability_score": reliability,
                "coordination_score": coordination,
                "optimization_score": optimization,
                "mode": mode,
                "recommendation": recommendation,
            },
        }

class ScenarioGenerationEngine:

    async def generate(self, prediction):

        score = prediction.get("score", 0)

        best_score = round(min(score + 4, 100), 2)
        expected_score = round(score, 2)
        worst_score = round(max(score - 8, 0), 2)

        scenarios = [
            {
                "name": "best_case",
                "score": best_score,
                "outcome": "high_success",
                "priority": "high",
            },
            {
                "name": "expected_case",
                "score": expected_score,
                "outcome": "expected_success",
                "priority": "medium",
            },
            {
                "name": "worst_case",
                "score": worst_score,
                "outcome": "reduced_success",
                "priority": "critical",
            },
        ]

        return {
            "status": "scenarios_generated",
            "scenarios": scenarios,
            "scenario_count": len(scenarios),
        }

class ScenarioRiskComparator:

    async def compare(self, scenarios):

        if not scenarios:
            return {
                "status": "comparison_completed",
                "comparison": {
                    "best_score": 0,
                    "expected_score": 0,
                    "worst_score": 0,
                    "risk_gap": 0,
                    "stability": "unknown",
                    "preferred_scenario": None,
                },
            }

        scores = {
            scenario["name"]: scenario.get(
                "score",
                0,
            )
            for scenario in scenarios
        }

        best_score = scores.get(
            "best_case",
            0,
        )

        expected_score = scores.get(
            "expected_case",
            0,
        )

        worst_score = scores.get(
            "worst_case",
            0,
        )

        risk_gap = round(
            best_score - worst_score,
            2,
        )

        if risk_gap <= 5:
            stability = "very_stable"

        elif risk_gap <= 10:
            stability = "stable"

        elif risk_gap <= 20:
            stability = "moderate"

        else:
            stability = "high_variance"

        if expected_score >= 90:
            preferred_scenario = "expected_case"

        elif best_score >= 90:
            preferred_scenario = "best_case"

        else:
            preferred_scenario = "worst_case"

        return {
            "status": "comparison_completed",
            "comparison": {
                "best_score": best_score,
                "expected_score": expected_score,
                "worst_score": worst_score,
                "risk_gap": risk_gap,
                "stability": stability,
                "preferred_scenario": preferred_scenario,
            },
        }

import asyncio

from app.core.foresight_intelligence.scenario_risk_comparator import (
    ScenarioRiskComparator,
)


async def run():

    comparator = ScenarioRiskComparator()

    result = await comparator.compare(
        [
            {
                "name": "best_case",
                "score": 99.45,
                "outcome": "high_success",
                "priority": "high",
            },
            {
                "name": "expected_case",
                "score": 95.45,
                "outcome": "expected_success",
                "priority": "medium",
            },
            {
                "name": "worst_case",
                "score": 87.45,
                "outcome": "reduced_success",
                "priority": "critical",
            },
        ]
    )

    print(result)

    assert result["status"] == (
        "comparison_completed"
    )

    comparison = result["comparison"]

    assert comparison["best_score"] == 99.45
    assert comparison["expected_score"] == 95.45
    assert comparison["worst_score"] == 87.45

    assert comparison["risk_gap"] == 12.0

    assert comparison["stability"] == (
        "moderate"
    )

    assert comparison["preferred_scenario"] == (
        "expected_case"
    )

    print(
        "PASS | Scenario Risk Comparator"
    )


asyncio.run(run())

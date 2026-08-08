import asyncio

from app.core.foresight_intelligence.foresight_orchestrator import (
    ForesightOrchestrator,
)


async def run():

    orchestrator = ForesightOrchestrator()

    result = await orchestrator.run(
        {
            "prediction": {
                "score": 95.45,
                "confidence": "very_high",
            },
            "strategies": [
                {
                    "name": "strategy_alpha",
                    "score": 84,
                },
                {
                    "name": "strategy_beta",
                    "score": 96,
                },
                {
                    "name": "strategy_gamma",
                    "score": 89,
                },
            ],
        }
    )

    print(result)

    assert result["status"] == (
        "foresight_completed"
    )

    assert result["foresight"]["status"] == (
        "foresight_analyzed"
    )

    assert result["foresight"]["foresight"]["score"] == (
        95.45
    )

    assert result["scenarios"]["status"] == (
        "scenarios_generated"
    )

    assert result["scenarios"]["scenario_count"] == 3

    scenarios = result["scenarios"]["scenarios"]

    assert scenarios[0]["score"] == 99.45
    assert scenarios[1]["score"] == 95.45
    assert scenarios[2]["score"] == 87.45

    assert result["comparison"]["status"] == (
        "comparison_completed"
    )

    comparison = result["comparison"]["comparison"]

    assert comparison["risk_gap"] == 12.0
    assert comparison["stability"] == "moderate"
    assert comparison["preferred_scenario"] == (
        "expected_case"
    )

    assert result["strategy"]["status"] == (
        "foresight_strategy_selected"
    )

    selected = result["strategy"]["selected_strategy"]

    assert selected["name"] == "strategy_beta"
    assert selected["adjusted_score"] == 100.53

    print(
        "PASS | Enterprise Foresight Orchestrator"
    )


asyncio.run(run())

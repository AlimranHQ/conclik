import asyncio

from app.core.foresight_intelligence.scenario_generation_engine import (
    ScenarioGenerationEngine,
)


async def run():

    engine = ScenarioGenerationEngine()

    result = await engine.generate(
        {
            "score": 95.45,
        }
    )

    print(result)

    assert result["status"] == (
        "scenarios_generated"
    )

    assert result["scenario_count"] == 3

    scenarios = result["scenarios"]

    assert scenarios[0]["name"] == (
        "best_case"
    )

    assert scenarios[0]["score"] == 99.45

    assert scenarios[1]["name"] == (
        "expected_case"
    )

    assert scenarios[1]["score"] == 95.45

    assert scenarios[2]["name"] == (
        "worst_case"
    )

    assert scenarios[2]["score"] == 87.45

    assert scenarios[2]["priority"] == (
        "critical"
    )

    print(
        "PASS | Scenario Generation Engine"
    )


asyncio.run(run())

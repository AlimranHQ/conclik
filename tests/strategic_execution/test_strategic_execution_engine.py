import asyncio

from app.core.strategic_execution.strategic_execution_engine import (
    StrategicExecutionEngine,
)


async def run():

    engine = StrategicExecutionEngine()

    result = await engine.assess(
        {
            "score": 94.65,
            "level": "critical",
        },
        {
            "score": 95.45,
            "posture": "proactive",
        },
    )

    print(result)

    assert result["status"] == (
        "strategic_execution_assessed"
    )

    execution = result["execution"]

    assert execution["readiness_score"] == 95.01

    assert execution["readiness"] == "high"

    assert execution["recommendation"] == (
        "proceed_with_strategic_execution"
    )

    assert execution["priority_score"] == 94.65
    assert execution["strategy_score"] == 95.45

    print(
        "PASS | Strategic Execution Engine"
    )


asyncio.run(run())

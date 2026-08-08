import asyncio

from app.core.strategic_execution.strategic_execution_orchestrator import (
    StrategicExecutionOrchestrator,
)


async def run():

    orchestrator = StrategicExecutionOrchestrator()

    result = await orchestrator.run(
        {
            "score": 94.65,
            "level": "critical",
        },
        {
            "score": 95.45,
            "posture": "proactive",
        },
        {
            "score": 7.53,
        },
        {
            "total": 100,
        },
    )

    print(result)

    assert result["status"] == (
        "strategic_execution_completed"
    )

    assert (
        result["execution"]["execution"]["readiness_score"]
        == 95.01
    )

    assert (
        result["allocation"]["allocation"]["allocated_resources"]
        == 90.0
    )

    assert (
        result["validation"]["validation"]["score"]
        == 93.01
    )

    assert (
        result["decision"]["decision"]["score"]
        == 93.78
    )

    assert (
        result["decision"]["decision"]["action"]
        == "authorize_strategic_execution"
    )

    print(
        "PASS | Enterprise Strategic Execution Orchestrator"
    )


asyncio.run(run())

import asyncio

from app.core.strategic_execution.strategic_execution_decision_engine import (
    StrategicExecutionDecisionEngine,
)


async def run():

    engine = StrategicExecutionDecisionEngine()

    result = await engine.decide(
        {
            "score": 93.01,
            "status": "execution_ready",
        },
        {
            "score": 95.45,
        },
        {
            "score": 7.53,
        },
    )

    print(result)

    assert result["status"] == (
        "strategic_execution_decision_ready"
    )

    decision = result["decision"]

    assert decision["score"] == 93.78

    assert decision["action"] == (
        "authorize_strategic_execution"
    )

    assert decision["priority"] == "critical"

    assert decision["validation_score"] == 93.01
    assert decision["strategy_score"] == 95.45
    assert decision["risk_score"] == 7.53

    print(
        "PASS | Strategic Execution Decision Engine"
    )


asyncio.run(run())

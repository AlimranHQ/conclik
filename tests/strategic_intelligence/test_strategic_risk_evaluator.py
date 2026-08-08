import asyncio

from app.core.strategic_intelligence.strategic_risk_evaluator import (
    StrategicRiskEvaluator,
)


async def run():

    evaluator = StrategicRiskEvaluator()

    result = await evaluator.evaluate(
        {
            "score": 95.45,
            "posture": "proactive",
        },
        {
            "risk_gap": 12.0,
            "stability": "moderate",
        },
    )

    print(result)

    assert result["status"] == (
        "strategic_risk_evaluated"
    )

    risk = result["risk"]

    assert risk["score"] == 7.53

    assert risk["level"] == "low"

    assert risk["mitigation"] == (
        "maintain_current_controls"
    )

    assert risk["strategy_score"] == (
        95.45
    )

    assert risk["risk_gap"] == 12.0

    print(
        "PASS | Strategic Risk Evaluator"
    )


asyncio.run(run())

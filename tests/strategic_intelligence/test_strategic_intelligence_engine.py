import asyncio

from app.core.strategic_intelligence.strategic_intelligence_engine import (
    StrategicIntelligenceEngine,
)


async def run():

    engine = StrategicIntelligenceEngine()

    result = await engine.analyze(
        {
            "score": 95.45,
            "scenario_strength": "strong",
            "horizon": "near_term",
        }
    )

    print(result)

    assert result["status"] == (
        "strategic_intelligence_analyzed"
    )

    strategy = result["strategy"]

    assert strategy["score"] == 95.45

    assert strategy["posture"] == (
        "proactive"
    )

    assert strategy["horizon"] == (
        "near_term"
    )

    assert strategy["scenario_strength"] == (
        "strong"
    )

    assert strategy["recommendation"] == (
        "execute_high_confidence_strategy"
    )

    print(
        "PASS | Strategic Intelligence Engine"
    )


asyncio.run(run())

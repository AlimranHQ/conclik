import asyncio

from app.core.foresight_intelligence.foresight_engine import (
    ForesightEngine,
)


async def run():

    engine = ForesightEngine()

    result = await engine.analyze(
        {
            "score": 95.45,
            "confidence": "very_high",
        }
    )

    print(result)

    assert result["status"] == (
        "foresight_analyzed"
    )

    foresight = result["foresight"]

    assert foresight["score"] == 95.45
    assert foresight["confidence"] == (
        "very_high"
    )

    assert foresight["scenario_strength"] == (
        "strong"
    )

    assert foresight["horizon"] == (
        "near_term"
    )

    assert foresight["recommendation"] == (
        "prepare_for_high_probability_outcome"
    )

    print(
        "PASS | Foresight Engine"
    )


asyncio.run(run())

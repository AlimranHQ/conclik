import asyncio

from app.core.adaptive_intelligence.adaptive_intelligence_engine import (
    AdaptiveIntelligenceEngine,
)


async def run():

    engine = AdaptiveIntelligenceEngine()

    result = await engine.adapt(
        {
            "learning": {
                "score": 94,
            },
            "reflection": {
                "score": 96,
            },
            "optimization": {
                "score": 95,
            },
            "meta_reasoning": {
                "score": 95,
            },
        }
    )

    print(result)

    assert result["status"] == "adaptation_completed"

    adaptation = result["adaptation"]

    assert adaptation["score"] == 95.0
    assert adaptation["mode"] == "continuous_adaptation"
    assert adaptation["recommendation"] == "evolve_strategy"

    assert adaptation["signals"]["learning"] == 94
    assert adaptation["signals"]["reflection"] == 96
    assert adaptation["signals"]["optimization"] == 95
    assert adaptation["signals"]["meta_reasoning"] == 95

    print("PASS | Adaptive Intelligence Engine")


asyncio.run(run())

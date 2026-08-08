import asyncio

from app.core.predictive_intelligence.predictive_intelligence_engine import (
    PredictiveIntelligenceEngine,
)


async def run():

    engine = PredictiveIntelligenceEngine()

    result = await engine.predict(
        {
            "adaptive_score": 95,
            "meta_reasoning_score": 95,
            "optimization_score": 96,
            "reflection_score": 96,
        }
    )

    print(result)

    assert result["status"] == (
        "prediction_completed"
    )

    prediction = result["prediction"]

    assert prediction["score"] == 95.45
    assert prediction["confidence"] == (
        "very_high"
    )

    assert prediction["expected_outcome"] == (
        "high_success_probability"
    )

    assert prediction["recommendation"] == (
        "proceed_with_current_strategy"
    )

    assert prediction["signals"]["adaptive"] == 95
    assert prediction["signals"]["meta_reasoning"] == 95
    assert prediction["signals"]["optimization"] == 96
    assert prediction["signals"]["reflection"] == 96

    print(
        "PASS | Predictive Intelligence Engine"
    )


asyncio.run(run())

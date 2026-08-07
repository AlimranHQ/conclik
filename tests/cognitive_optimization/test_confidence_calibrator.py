import asyncio

from app.core.cognitive_optimization.confidence_calibrator import (
    ConfidenceCalibrator,
)


async def run():

    calibrator = ConfidenceCalibrator()

    result = await calibrator.calibrate(
        reflection_score=96,
        strategy_score=94,
        memory_confidence=0.98,
    )

    print(result)

    assert result["status"] == "confidence_calibrated"

    confidence = result["confidence"]

    assert 0.0 <= confidence["value"] <= 1.0
    assert confidence["value"] >= 0.90
    assert confidence["level"] == "very_high"

    assert "reflection" in confidence["sources"]
    assert "strategy" in confidence["sources"]
    assert "memory" in confidence["sources"]

    print("PASS | Confidence Calibration Engine")


asyncio.run(run())

class ConfidenceCalibrator:

    async def calibrate(
        self,
        reflection_score,
        strategy_score,
        memory_confidence,
    ):

        reflection = max(0.0, min(reflection_score / 100, 1.0))
        strategy = max(0.0, min(strategy_score / 100, 1.0))
        memory = max(0.0, min(memory_confidence, 1.0))

        calibrated = round(
            (
                reflection * 0.35
                + strategy * 0.35
                + memory * 0.30
            ),
            4,
        )

        if calibrated >= 0.90:
            level = "very_high"
        elif calibrated >= 0.75:
            level = "high"
        elif calibrated >= 0.50:
            level = "moderate"
        else:
            level = "low"

        return {
            "status": "confidence_calibrated",
            "confidence": {
                "value": calibrated,
                "level": level,
                "sources": {
                    "reflection": reflection,
                    "strategy": strategy,
                    "memory": memory,
                },
            },
        }

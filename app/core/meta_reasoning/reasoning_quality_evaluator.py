class ReasoningQualityEvaluator:

    async def evaluate(self, reasoning):

        correctness = reasoning.get("correctness", 0)
        consistency = reasoning.get("consistency", 0)
        efficiency = reasoning.get("efficiency", 0)
        reliability = reasoning.get("reliability", 0)

        quality_score = round(
            (
                correctness
                + consistency
                + efficiency
                + reliability
            ) / 4,
            2,
        )

        if quality_score >= 90:
            quality = "excellent"
        elif quality_score >= 75:
            quality = "good"
        elif quality_score >= 50:
            quality = "moderate"
        else:
            quality = "weak"

        return {
            "status": "reasoning_quality_evaluated",
            "quality": {
                "score": quality_score,
                "level": quality,
                "metrics": {
                    "correctness": correctness,
                    "consistency": consistency,
                    "efficiency": efficiency,
                    "reliability": reliability,
                },
            },
        }

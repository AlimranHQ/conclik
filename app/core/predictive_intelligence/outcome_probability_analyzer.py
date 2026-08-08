class OutcomeProbabilityAnalyzer:

    async def analyze(self, prediction):

        score = prediction.get("score", 0)

        success_probability = round(
            min(score, 100) / 100,
            3,
        )

        remaining_probability = round(
            1 - success_probability,
            3,
        )

        neutral_probability = round(
            remaining_probability * 0.60,
            3,
        )

        risk_probability = round(
            remaining_probability * 0.40,
            3,
        )

        total = round(
            success_probability
            + neutral_probability
            + risk_probability,
            3,
        )

        if success_probability >= neutral_probability and \
                success_probability >= risk_probability:

            dominant_outcome = "success"

        elif neutral_probability >= risk_probability:

            dominant_outcome = "neutral"

        else:

            dominant_outcome = "risk"

        return {
            "status": "probability_analyzed",
            "probability": {
                "success": success_probability,
                "neutral": neutral_probability,
                "risk": risk_probability,
                "total": total,
                "dominant_outcome": dominant_outcome,
            },
        }

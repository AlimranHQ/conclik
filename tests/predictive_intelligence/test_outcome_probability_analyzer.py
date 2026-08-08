import asyncio

from app.core.predictive_intelligence.outcome_probability_analyzer import (
    OutcomeProbabilityAnalyzer,
)


async def run():

    analyzer = OutcomeProbabilityAnalyzer()

    result = await analyzer.analyze(
        {
            "score": 95.45,
        }
    )

    print(result)

    assert result["status"] == (
        "probability_analyzed"
    )

    probability = result["probability"]

    assert probability["success"] == 0.955
    assert probability["neutral"] == 0.027
    assert probability["risk"] == 0.018
    assert probability["total"] == 1.0

    assert probability["dominant_outcome"] == (
        "success"
    )

    print(
        "PASS | Outcome Probability Analyzer"
    )


asyncio.run(run())

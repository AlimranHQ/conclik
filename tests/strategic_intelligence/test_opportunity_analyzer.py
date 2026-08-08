import asyncio

from app.core.strategic_intelligence.opportunity_analyzer import (
    OpportunityAnalyzer,
)


async def run():

    analyzer = OpportunityAnalyzer()

    result = await analyzer.analyze(
        {
            "score": 95.45,
            "posture": "proactive",
        },
        {
            "score": 95.45,
            "scenario_strength": "strong",
        },
    )

    print(result)

    assert result["status"] == (
        "opportunity_analyzed"
    )

    opportunity = result["opportunity"]

    assert opportunity["score"] == 95.45

    assert opportunity["priority"] == (
        "high"
    )

    assert opportunity["action"] == (
        "capture_opportunity"
    )

    assert opportunity["strategy_score"] == (
        95.45
    )

    assert opportunity["foresight_score"] == (
        95.45
    )

    print(
        "PASS | Opportunity Analyzer"
    )


asyncio.run(run())

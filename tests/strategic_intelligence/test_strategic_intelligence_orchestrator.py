import asyncio

from app.core.strategic_intelligence.strategic_intelligence_orchestrator import (
    StrategicIntelligenceOrchestrator,
)


async def run():

    orchestrator = (
        StrategicIntelligenceOrchestrator()
    )

    result = await orchestrator.run(
        {
            "score": 95.45,
            "confidence": "very_high",
            "scenario_strength": "strong",
            "horizon": "near_term",
            "recommendation": (
                "prepare_for_high_probability_outcome"
            ),
        },
        {
            "best_score": 99.45,
            "expected_score": 95.45,
            "worst_score": 87.45,
            "risk_gap": 12.0,
            "stability": "moderate",
            "preferred_scenario": "expected_case",
        },
    )

    print(result)

    assert result["status"] == (
        "strategic_intelligence_completed"
    )

    intelligence = result["intelligence"]
    assert intelligence["status"] == (
        "strategic_intelligence_analyzed"
    )

    assert intelligence["strategy"]["posture"] == (
        "proactive"
    )

    opportunity = result["opportunity"]
    assert opportunity["status"] == (
        "opportunity_analyzed"
    )

    assert opportunity["opportunity"]["score"] == (
        95.45
    )

    risk = result["risk"]
    assert risk["status"] == (
        "strategic_risk_evaluated"
    )

    assert risk["risk"]["score"] == 7.53

    optimization = result["optimization"]
    assert optimization["status"] == (
        "long_term_strategy_optimized"
    )

    assert optimization["optimization"]["score"] == (
        95.0
    )

    priority = result["priority"]
    assert priority["status"] == (
        "strategy_priority_calculated"
    )

    assert priority["priority"]["score"] == (
        94.65
    )

    assert priority["priority"]["level"] == (
        "critical"
    )

    assert priority["priority"]["action"] == (
        "execute_priority_strategy"
    )

    print(
        "PASS | Enterprise Strategic Intelligence "
        "Orchestrator"
    )


asyncio.run(run())

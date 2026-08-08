import asyncio

from app.core.adaptive_intelligence.adaptive_intelligence_orchestrator import (
    AdaptiveIntelligenceOrchestrator,
)


async def run():

    orchestrator = AdaptiveIntelligenceOrchestrator()

    result = await orchestrator.run(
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
            "strategies": [
                {
                    "name": "strategy_alpha",
                    "score": 84,
                },
                {
                    "name": "strategy_beta",
                    "score": 96,
                },
                {
                    "name": "strategy_gamma",
                    "score": 89,
                },
            ],
        }
    )

    print(result)

    assert result["status"] == (
        "adaptive_intelligence_completed"
    )

    assert result["adaptation"]["status"] == (
        "adaptation_completed"
    )

    assert result["adaptation"]["adaptation"]["score"] == (
        95.0
    )

    assert result["strategy"]["status"] == (
        "strategy_evolved"
    )

    assert result["strategy"]["selected_strategy"]["name"] == (
        "strategy_beta"
    )

    assert result["strategy"]["selected_strategy"]["evolved_score"] == (
        100
    )

    assert result["feedback"]["status"] == (
        "learning_feedback_generated"
    )

    assert result["feedback"]["feedback"]["score"] == (
        96.1
    )

    assert result["feedback"]["feedback"]["signal"] == (
        "strong_positive"
    )

    assert result["decision"]["status"] == (
        "adaptive_decision_ready"
    )

    assert result["decision"]["decision"]["score"] == (
        97.08
    )

    assert result["decision"]["decision"]["action"] == (
        "apply_adaptive_strategy"
    )

    assert result["decision"]["decision"]["priority"] == (
        "high"
    )

    print(
        "PASS | Enterprise Adaptive Intelligence Orchestrator"
    )


asyncio.run(run())

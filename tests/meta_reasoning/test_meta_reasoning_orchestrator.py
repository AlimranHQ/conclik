import asyncio

from app.core.meta_reasoning.meta_reasoning_orchestrator import (
    MetaReasoningOrchestrator,
)


async def run():

    orchestrator = MetaReasoningOrchestrator()

    result = await orchestrator.run(
        {
            "reasoning": {
                "score": 95,
            },
            "reflection": {
                "score": 96,
            },
            "optimization": {
                "score": 94,
            },
            "quality": {
                "correctness": 96,
                "consistency": 94,
                "efficiency": 92,
                "reliability": 98,
            },
            "strategies": [
                {
                    "name": "analytical_reasoning",
                    "score": 84,
                },
                {
                    "name": "adaptive_reasoning",
                    "score": 96,
                },
                {
                    "name": "exploratory_reasoning",
                    "score": 88,
                },
            ],
        }
    )

    print(result)

    assert result["status"] == (
        "meta_reasoning_completed"
    )

    assert result["meta_reasoning"]["status"] == (
        "meta_reasoning_analyzed"
    )

    assert result["quality"]["status"] == (
        "reasoning_quality_evaluated"
    )

    assert result["quality"]["quality"]["level"] == (
        "excellent"
    )

    assert result["strategy"]["status"] == (
        "reasoning_strategy_selected"
    )

    assert result["strategy"]["selected_strategy"]["name"] == (
        "adaptive_reasoning"
    )

    assert result["decision"]["status"] == (
        "meta_reasoning_decision_ready"
    )

    assert result["decision"]["decision"]["action"] == (
        "retain_and_optimize"
    )

    assert result["decision"]["decision"]["priority"] == (
        "high"
    )

    print("PASS | Enterprise Meta-Reasoning Orchestrator")


asyncio.run(run())

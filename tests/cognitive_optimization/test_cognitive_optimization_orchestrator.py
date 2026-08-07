import asyncio

from app.core.cognitive_optimization.cognitive_optimization_orchestrator import (
    CognitiveOptimizationOrchestrator,
)


async def run():

    orchestrator = CognitiveOptimizationOrchestrator()

    result = await orchestrator.run(
        {
            "reflection": {
                "score": 96,
            },
            "strategy": {
                "score": 94,
            },
            "strategies": [
                {
                    "name": "strategy_alpha",
                    "score": 82,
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
            "memory": {
                "confidence": 0.98,
            },
        }
    )

    print(result)

    assert result["status"] == (
        "cognitive_optimization_completed"
    )

    assert result["optimization"]["status"] == (
        "optimization_completed"
    )

    assert result["strategy"]["status"] == (
        "strategy_optimized"
    )

    assert result["strategy"]["selected_strategy"]["name"] == (
        "strategy_beta"
    )

    assert result["confidence"]["status"] == (
        "confidence_calibrated"
    )

    assert result["confidence"]["confidence"]["level"] == (
        "very_high"
    )

    assert result["policy"]["status"] == (
        "policy_optimized"
    )

    assert result["policy"]["policy"]["mode"] == (
        "aggressive_optimization"
    )

    assert result["policy"]["policy"]["strategy"]["name"] == (
        "strategy_beta"
    )

    print("PASS | Enterprise Cognitive Optimization Orchestrator")


asyncio.run(run())

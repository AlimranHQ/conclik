import asyncio

from app.core.cognitive_optimization.cognitive_optimization_engine import (
    CognitiveOptimizationEngine,
)


async def run():

    engine = CognitiveOptimizationEngine()

    result = await engine.optimize(
        {
            "reflection": {
                "score": 96
            },
            "strategy": {
                "score": 94
            },
            "memory": {
                "confidence": 0.98
            },
        }
    )

    print(result)

    assert result["status"] == "optimization_completed"

    optimization = result["optimization"]

    assert optimization["score"] > 90
    assert optimization["reflection_score"] == 96
    assert optimization["strategy_score"] == 94
    assert optimization["memory_confidence"] == 0.98
    assert optimization["recommendation"] == "optimize_incrementally"

    print("PASS | Cognitive Optimization Engine")


asyncio.run(run())

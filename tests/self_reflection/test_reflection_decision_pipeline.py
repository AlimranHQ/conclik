import asyncio

from app.core.self_reflection.reflection_decision_pipeline import (
    ReflectionDecisionPipeline,
)


async def run():

    pipeline = ReflectionDecisionPipeline()

    result = await pipeline.evaluate(
        {
            "recommended_action": "keep_strategy",
            "confidence": 0.98,
            "insight": "Execution strategy is effective."
        }
    )

    print(result)

    assert result["status"] == "decision_ready"
    assert result["decision"]["action"] == "keep_strategy"
    assert result["decision"]["priority"] == "high"
    assert result["decision"]["confidence"] >= 0.95

    print("PASS | Reflection Decision Pipeline")


asyncio.run(run())

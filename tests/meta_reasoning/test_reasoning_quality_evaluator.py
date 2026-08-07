import asyncio

from app.core.meta_reasoning.reasoning_quality_evaluator import (
    ReasoningQualityEvaluator,
)


async def run():

    evaluator = ReasoningQualityEvaluator()

    result = await evaluator.evaluate(
        {
            "correctness": 96,
            "consistency": 94,
            "efficiency": 92,
            "reliability": 98,
        }
    )

    print(result)

    assert result["status"] == "reasoning_quality_evaluated"

    quality = result["quality"]

    assert quality["score"] == 95.0
    assert quality["level"] == "excellent"

    assert quality["metrics"]["correctness"] == 96
    assert quality["metrics"]["consistency"] == 94
    assert quality["metrics"]["efficiency"] == 92
    assert quality["metrics"]["reliability"] == 98

    print("PASS | Reasoning Quality Evaluator")


asyncio.run(run())

import asyncio

from app.core.meta_reasoning.meta_reasoning_engine import (
    MetaReasoningEngine,
)


async def run():

    engine = MetaReasoningEngine()

    result = await engine.analyze(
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
        }
    )

    print(result)

    assert result["status"] == "meta_reasoning_analyzed"

    meta = result["meta_reasoning"]

    assert meta["score"] == 95.0
    assert meta["quality"] == "excellent"
    assert meta["recommendation"] == "retain_reasoning_strategy"

    assert meta["sources"]["reasoning"] == 95
    assert meta["sources"]["reflection"] == 96
    assert meta["sources"]["optimization"] == 94

    print("PASS | Meta-Reasoning Engine")


asyncio.run(run())

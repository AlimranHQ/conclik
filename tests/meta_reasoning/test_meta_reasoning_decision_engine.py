import asyncio

from app.core.meta_reasoning.meta_reasoning_decision_engine import (
    MetaReasoningDecisionEngine,
)


async def run():

    engine = MetaReasoningDecisionEngine()

    result = await engine.decide(
        meta_reasoning={
            "score": 95,
        },
        quality={
            "score": 95,
        },
        selected_strategy={
            "name": "adaptive_reasoning",
            "adjusted_score": 95.7,
        },
    )

    print(result)

    assert result["status"] == (
        "meta_reasoning_decision_ready"
    )

    decision = result["decision"]

    assert decision["score"] == 95.21
    assert decision["action"] == "retain_and_optimize"
    assert decision["priority"] == "high"
    assert decision["strategy"]["name"] == (
        "adaptive_reasoning"
    )

    print("PASS | Meta-Reasoning Decision Engine")


asyncio.run(run())

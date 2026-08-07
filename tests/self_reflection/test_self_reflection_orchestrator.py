import asyncio

from app.core.self_reflection.self_reflection_orchestrator import (
    SelfReflectionOrchestrator,
)


async def run():

    orchestrator = SelfReflectionOrchestrator()

    result = await orchestrator.run(
        {
            "score": 97
        }
    )

    print(result)

    assert result["status"] == "self_reflection_completed"
    assert result["reflection"]["status"] == "reflection_completed"
    assert result["knowledge"]["status"] == "knowledge_generated"
    assert result["decision"]["status"] == "decision_ready"
    assert result["memory"]["status"] == "memory_integrated"

    print("PASS | Self Reflection Orchestrator")


asyncio.run(run())

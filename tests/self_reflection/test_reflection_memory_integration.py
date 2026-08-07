import asyncio

from app.core.self_reflection.reflection_memory_integration import (
    ReflectionMemoryIntegration,
)


async def run():

    engine = ReflectionMemoryIntegration()

    result = await engine.integrate(
        {
            "score": 96,
            "summary": "Execution analyzed successfully."
        },
        {
            "score": 96,
            "confidence": 0.98,
            "recommended_action": "keep_strategy"
        },
        {
            "action": "keep_strategy",
            "priority": "high"
        }
    )

    print(result)

    assert result["status"] == "memory_integrated"
    assert result["memory_updated"] is True
    assert "reflection" in result["memory_record"]
    assert "knowledge" in result["memory_record"]
    assert "decision" in result["memory_record"]

    print("PASS | Reflection Memory Integration")


asyncio.run(run())

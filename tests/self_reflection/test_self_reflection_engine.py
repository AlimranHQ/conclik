import asyncio

from app.core.self_reflection.self_reflection_engine import SelfReflectionEngine

async def run():
    engine = SelfReflectionEngine()

    result = await engine.reflect({"score": 96})

    print(result)

    assert result["status"] == "reflection_completed"
    assert result["reflection"]["score"] == 96
    assert "summary" in result["reflection"]
    assert "recommendation" in result["reflection"]

    print("PASS | Self Reflection Engine")

asyncio.run(run())

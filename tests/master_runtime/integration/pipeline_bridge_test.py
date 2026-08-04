import asyncio

from app.core.master_runtime.integration.pipeline_bridge import pipeline_bridge


print("=== Pipeline Bridge Test ===")


async def main():

    result = await pipeline_bridge.execute(
        "Build Conclik AI Operating System"
    )

    print(result)

    assert result["status"] == "pipeline_connected"
    assert result["goal"] == "Build Conclik AI Operating System"

    assert result["pipeline"]["status"] == "pipeline_completed"

    print("PASS | Pipeline Bridge working")


asyncio.run(main())

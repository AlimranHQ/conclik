import asyncio

from app.core.master_runtime.integration.brain_bridge import brain_bridge


print("=== Brain Bridge Test ===")


async def main():

    result = await brain_bridge.execute(
        "Build Conclik AI Operating System"
    )

    print(result)

    assert result["status"] == "brain_connected"
    assert result["goal"] == "Build Conclik AI Operating System"

    assert result["brain"]["status"] == "brain_ready"

    print("PASS | Brain Bridge working")


asyncio.run(main())

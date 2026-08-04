import asyncio

from app.core.master_runtime.orchestrator.master_orchestrator import (
    master_orchestrator,
)


print("=== Master Orchestrator Test ===")


async def main():

    result = await master_orchestrator.run(
        "Build Conclik AI Operating System"
    )

    print(result)

    assert result["status"] == "orchestration_completed"
    assert result["goal"] == "Build Conclik AI Operating System"

    assert (
        result["execution"]["status"]
        == "execution_completed"
    )

    assert (
        result["execution"]["pipeline"]["status"]
        == "pipeline_connected"
    )

    print("PASS | Master Orchestrator working")


asyncio.run(main())

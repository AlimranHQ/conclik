import asyncio

from app.core.distributed_orchestrator.distributed_runtime import (
    distributed_runtime,
)

print("=== Distributed Runtime Test ===")


async def main():

    result = await distributed_runtime.run(
        "Build AI YouTube Automation"
    )

    print(result["status"])

    assert result["status"] == "distributed_runtime_ready"

    print("PASS | Distributed Runtime")


if __name__ == "__main__":
    asyncio.run(main())

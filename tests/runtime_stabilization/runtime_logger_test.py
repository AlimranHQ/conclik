import asyncio

from app.core.runtime_stabilization.runtime_logger import (
    runtime_logger,
)


print("=== Runtime Logger Test ===")


async def main():

    await runtime_logger.info(
        "MasterRuntime",
        "Runtime started"
    )

    await runtime_logger.warning(
        "DecisionEngine",
        "Optimization required"
    )

    await runtime_logger.error(
        "RecoveryEngine",
        "Recovery executed"
    )

    result = await runtime_logger.get_logs()

    print(result)

    assert result["status"] == "logs_ready"
    assert result["count"] == 3

    assert result["logs"][0]["level"] == "INFO"
    assert result["logs"][1]["level"] == "WARNING"
    assert result["logs"][2]["level"] == "ERROR"

    print("PASS | Unified Runtime Logger")


asyncio.run(main())

import asyncio

from app.core.runtime_stabilization.error_handler.error_handler import (
    error_handler,
)

from app.core.runtime_stabilization.runtime_logger import (
    runtime_logger,
)


print("=== Error Handler + Logger Integration Test ===")


async def main():

    # পরিষ্কার state থেকে শুরু
    runtime_logger.logs.clear()

    try:
        raise RuntimeError("Integration test failure")

    except Exception as e:
        result = await error_handler.handle(
            "IntegrationTest",
            e,
        )

    logs = await runtime_logger.get_logs()

    print(result)
    print(logs)

    assert result["status"] == "handled"
    assert logs["status"] == "logs_ready"
    assert logs["count"] == 1
    assert logs["logs"][0]["level"] == "ERROR"
    assert logs["logs"][0]["component"] == "IntegrationTest"
    assert logs["logs"][0]["message"] == "Integration test failure"

    print("PASS | Error Handler + Logger Integration")


asyncio.run(main())

import asyncio

from app.core.runtime_stabilization.error_handler.error_handler import (
    error_handler,
)


print("=== Central Error Handler Test ===")


async def main():

    try:
        raise RuntimeError("Sample runtime failure")

    except Exception as e:

        result = await error_handler.handle(
            "MasterRuntime",
            e
        )

    print(result)

    assert result["status"] == "handled"
    assert result["component"] == "MasterRuntime"
    assert result["severity"] == "ERROR"
    assert result["recovered"] is True
    assert "Sample runtime failure" in result["error"]

    print("PASS | Central Error Handler")


asyncio.run(main())

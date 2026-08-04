import asyncio

from app.core.autonomous_action.router.command_router import (
    command_router,
)


print("=== Command Router Test ===")


async def main():

    result = await command_router.run(
        {
            "action": "optimize_runtime",
            "result": "success",
        }
    )

    print(result)

    assert result["status"] == "command_routed"
    assert result["action"] == "optimize_runtime"
    assert result["destination"] == "runtime"

    print("PASS | Command Router working")


asyncio.run(main())

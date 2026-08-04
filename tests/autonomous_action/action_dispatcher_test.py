import asyncio

from app.core.autonomous_action.action_dispatcher import (
    action_dispatcher,
)


print("=== Action Dispatcher Test ===")


async def main():

    result = await action_dispatcher.run(
        {
            "action": "optimize_runtime",
        }
    )

    print(result)

    assert result["status"] == "action_dispatched"
    assert result["action"] == "optimize_runtime"

    print("PASS | Action Dispatcher working")


asyncio.run(main())

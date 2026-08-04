import asyncio

from app.core.autonomous_action.executor.action_executor import (
    action_executor,
)


print("=== Action Executor Test ===")


async def main():

    result = await action_executor.run(
        {
            "action": "optimize_runtime",
        }
    )

    print(result)

    assert result["status"] == "action_executed"
    assert result["action"] == "optimize_runtime"
    assert result["result"] == "success"

    print("PASS | Action Executor working")


asyncio.run(main())

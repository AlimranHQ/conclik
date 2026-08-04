import asyncio

from app.core.autonomous_action.recovery.recovery_executor import (
    recovery_executor,
)


print("=== Recovery Executor Test ===")


async def main():

    normal = await recovery_executor.run(
        {
            "action": "optimize_runtime",
        }
    )

    print(normal)

    assert normal["status"] == "recovery_completed"
    assert normal["recovery"] is False


    recovery = await recovery_executor.run(
        {
            "action": "execute_recovery",
        }
    )

    print(recovery)

    assert recovery["status"] == "recovery_completed"
    assert recovery["recovery"] is True

    print("PASS | Recovery Executor working")


asyncio.run(main())

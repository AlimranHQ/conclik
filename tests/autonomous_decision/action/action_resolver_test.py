import asyncio

from app.core.autonomous_decision.action.action_resolver import (
    action_resolver,
)


print("=== Action Resolver Test ===")


async def main():

    monitor = await action_resolver.run(
        {
            "strategy": "keep_strategy",
        }
    )

    print(monitor)

    assert monitor["status"] == "action_resolved"
    assert (
        monitor["action"]
        == "continue_monitoring"
    )


    optimize = await action_resolver.run(
        {
            "strategy": "improve_strategy",
        }
    )

    print(optimize)

    assert (
        optimize["action"]
        == "optimize_runtime"
    )


    recovery = await action_resolver.run(
        {
            "strategy": "recovery_strategy",
        }
    )

    print(recovery)

    assert (
        recovery["action"]
        == "execute_recovery"
    )


    print("PASS | Action Resolver working")


asyncio.run(main())

import asyncio

from app.core.autonomous_decision.strategy.strategy_selector import (
    strategy_selector,
)


print("=== Strategy Selector Test ===")


async def main():

    keep = await strategy_selector.run(
        {
            "decision": "continue",
        }
    )

    print(keep)

    assert keep["status"] == "strategy_selected"
    assert (
        keep["strategy"]
        == "keep_strategy"
    )


    improve = await strategy_selector.run(
        {
            "decision": "optimize",
        }
    )

    print(improve)

    assert (
        improve["strategy"]
        == "improve_strategy"
    )


    recovery = await strategy_selector.run(
        {
            "decision": "recover",
        }
    )

    print(recovery)

    assert (
        recovery["strategy"]
        == "recovery_strategy"
    )


    print("PASS | Strategy Selector working")


asyncio.run(main())

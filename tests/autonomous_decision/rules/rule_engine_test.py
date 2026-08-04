import asyncio

from app.core.autonomous_decision.rules.rule_engine import (
    rule_engine,
)


print("=== Decision Rules Engine Test ===")


async def main():

    healthy = await rule_engine.run(
        {
            "status": "completed",
            "score": 100,
        }
    )

    print(healthy)

    assert healthy["status"] == "rules_evaluated"
    assert (
        healthy["decision"]
        == "continue"
    )
    assert (
        "execution_healthy"
        in healthy["rules"]
    )


    optimize = await rule_engine.run(
        {
            "status": "completed",
            "score": 50,
        }
    )

    print(optimize)

    assert (
        optimize["decision"]
        == "optimize"
    )


    failure = await rule_engine.run(
        {
            "status": "failed",
            "score": 0,
        }
    )

    print(failure)

    assert (
        failure["decision"]
        == "recover"
    )


    print("PASS | Decision Rules Engine working")


asyncio.run(main())

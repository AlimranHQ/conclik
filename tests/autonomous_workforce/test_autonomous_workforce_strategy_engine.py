import asyncio

from app.core.autonomous_workforce.autonomous_workforce_strategy_engine import (
    AutonomousWorkforceStrategyEngine,
)


async def run():
    engine = AutonomousWorkforceStrategyEngine()

    result = await engine.select()

    print(result)

    strategy = result["strategy"]

    assert result["status"] == "autonomous_workforce_strategy_selected"
    assert strategy["strategy_count"] == 3
    assert strategy["selected_strategy"]["name"] == "strategy_beta"
    assert strategy["strategy_score"] >= 90
    assert strategy["mode"] == "scalable_autonomous_workforce"
    assert strategy["recommendation"] == "deploy_selected_workforce_strategy"

    print("PASS | Autonomous Workforce Strategy Engine")


if __name__ == "__main__":
    asyncio.run(run())

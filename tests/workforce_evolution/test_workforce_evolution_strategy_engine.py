import asyncio

from app.core.workforce_evolution.workforce_evolution_strategy_engine import (
    WorkforceEvolutionStrategyEngine,
)


async def run():
    engine = WorkforceEvolutionStrategyEngine()

    analysis = {
        "capability_score": 96.14,
        "weakest_capability": "performance",
        "priority": "low",
    }

    result = await engine.select(analysis)

    print(result)

    strategy = result["strategy"]

    assert result["status"] == (
        "workforce_evolution_strategy_selected"
    )

    assert strategy["selected_strategy"]["name"] == (
        "evolution_strategy_beta"
    )

    assert strategy["selected_strategy"]["evolution_score"] == 96.92

    assert strategy["strategy_count"] == 3
    assert strategy["capability_score"] == 96.14
    assert strategy["weakest_capability"] == "performance"
    assert strategy["priority"] == "low"
    assert strategy["mode"] == "continuous_workforce_evolution"
    assert strategy["recommendation"] == (
        "deploy_selected_evolution_strategy"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Evolution Strategy Engine")

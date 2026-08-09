import asyncio

from app.core.workforce_evolution.workforce_evolution_engine import (
    WorkforceEvolutionEngine,
)


async def run():
    engine = WorkforceEvolutionEngine()

    workforce = {
        "learning_score": 96.14,
        "performance_score": 95.33,
        "reliability_score": 95.33,
        "coordination_score": 95.67,
        "optimization_score": 98.22,
    }

    result = await engine.evolve(workforce)

    print(result)

    evolution = result["evolution"]

    assert result["status"] == "workforce_evolution_completed"
    assert evolution["evolution_score"] == 96.14
    assert evolution["learning_score"] == 96.14
    assert evolution["performance_score"] == 95.33
    assert evolution["reliability_score"] == 95.33
    assert evolution["coordination_score"] == 95.67
    assert evolution["optimization_score"] == 98.22
    assert evolution["mode"] == "continuous_workforce_evolution"
    assert evolution["recommendation"] == "advance_workforce_capabilities"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Evolution Engine")

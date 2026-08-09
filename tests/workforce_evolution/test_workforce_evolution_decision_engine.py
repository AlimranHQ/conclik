import asyncio

from app.core.workforce_evolution.workforce_evolution_decision_engine import (
    WorkforceEvolutionDecisionEngine,
)


async def run():
    engine = WorkforceEvolutionDecisionEngine()

    evolution = {
        "evolution_score": 96.14,
    }

    analysis = {
        "capability_score": 96.14,
    }

    strategy = {
        "selected_strategy": {
            "name": "evolution_strategy_beta",
            "evolution_score": 96.92,
        },
    }

    result = await engine.decide(
        evolution,
        analysis,
        strategy,
    )

    print(result)

    decision = result["decision"]

    assert result["status"] == (
        "workforce_evolution_decision_ready"
    )

    assert decision["score"] == 96.4

    assert decision["action"] == (
        "authorize_workforce_evolution"
    )

    assert decision["status"] == "evolution_authorized"
    assert decision["priority"] == "low"
    assert decision["evolution_score"] == 96.14
    assert decision["capability_score"] == 96.14
    assert decision["strategy_score"] == 96.92
    assert decision["selected_strategy"] == (
        "evolution_strategy_beta"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Evolution Decision Engine")

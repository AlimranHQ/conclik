import asyncio

from app.core.workforce_learning.workforce_learning_decision_engine import (
    WorkforceLearningDecisionEngine,
)


async def run():
    engine = WorkforceLearningDecisionEngine()

    learning = {
        "learning_score": 96.14,
    }

    analysis = {
        "pattern_score": 96.14,
        "priority": "low",
    }

    strategy = {
        "selected_strategy": {
            "name": "strategy_beta",
            "learning_score": 96.88,
        },
    }

    result = await engine.decide(
        learning,
        analysis,
        strategy,
    )

    print(result)

    decision = result["decision"]

    assert result["status"] == "workforce_learning_decision_ready"
    assert decision["score"] == 96.39
    assert (
        decision["action"]
        == "deploy_continuous_learning_strategy"
    )
    assert decision["status"] == "learning_authorized"
    assert decision["priority"] == "low"
    assert decision["learning_score"] == 96.14
    assert decision["pattern_score"] == 96.14
    assert decision["strategy_score"] == 96.88
    assert decision["selected_strategy"] == "strategy_beta"
    assert decision["source_priority"] == "low"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Learning Decision Engine")

import asyncio

from app.core.workforce_learning.workforce_learning_orchestrator import (
    WorkforceLearningOrchestrator,
)


async def run():
    orchestrator = WorkforceLearningOrchestrator()

    workforce = {
        "performance_score": 95.33,
        "reliability_score": 95.33,
        "coordination_score": 95.67,
        "optimization_score": 98.22,
    }

    result = await orchestrator.run(workforce)

    print(result)

    assert result["status"] == "workforce_learning_completed"

    learning = result["learning"]["learning"]
    analysis = result["analysis"]["analysis"]
    strategy = result["strategy"]["strategy"]
    decision = result["decision"]["decision"]

    assert learning["learning_score"] == 96.14

    assert analysis["pattern_score"] == 96.14
    assert analysis["pattern_count"] == 4

    assert strategy["selected_strategy"]["name"] == "strategy_beta"
    assert strategy["selected_strategy"]["learning_score"] == 96.88

    assert decision["score"] == 96.39
    assert decision["action"] == (
        "deploy_continuous_learning_strategy"
    )
    assert decision["status"] == "learning_authorized"
    assert decision["priority"] == "low"
    assert decision["selected_strategy"] == "strategy_beta"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Enterprise Workforce Learning Orchestrator")

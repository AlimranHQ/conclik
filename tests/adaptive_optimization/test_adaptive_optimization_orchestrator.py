import asyncio

from app.core.adaptive_optimization.adaptive_optimization_orchestrator import (
    AdaptiveOptimizationOrchestrator,
)


async def run():

    orchestrator = AdaptiveOptimizationOrchestrator()

    result = await orchestrator.run()

    print(result)

    optimization = result["optimization"]["optimization"]
    gap = result["gap"]["analysis"]
    strategy = result["strategy"]["strategy"]
    decision = result["decision"]["decision"]

    assert result["status"] == "adaptive_optimization_completed"

    assert optimization["optimized_score"] == 98.22
    assert optimization["target_score"] == 105.60
    assert optimization["passed"] is True

    assert gap["optimization_gap"] == 7.38
    assert gap["priority"] == "high"

    assert strategy["selected_strategy"]["name"] == "strategy_beta"
    assert strategy["selected_strategy"]["optimized_score"] == 99.69
    assert strategy["mode"] == "aggressive_optimization"

    assert decision["score"] == 96.84
    assert decision["action"] == "execute_aggressive_optimization"
    assert decision["status"] == "optimization_authorized"
    assert decision["score"] >= 90

    print("PASS | Enterprise Adaptive Optimization Orchestrator")


if __name__ == "__main__":
    asyncio.run(run())

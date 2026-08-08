import asyncio

from app.core.adaptive_optimization.adaptive_optimization_decision_engine import (
    AdaptiveOptimizationDecisionEngine,
)


async def run():

    engine = AdaptiveOptimizationDecisionEngine()

    result = await engine.decide()

    print(result)

    decision = result["decision"]

    assert result["status"] == "adaptive_optimization_decision_ready"

    assert decision["score"] == 96.84
    assert decision["action"] == "execute_aggressive_optimization"
    assert decision["status"] == "optimization_authorized"
    assert decision["priority"] == "high"

    assert decision["optimized_score"] == 98.22
    assert decision["optimization_gap"] == 7.38

    assert decision["strategy"]["name"] == "strategy_beta"
    assert decision["strategy"]["optimized_score"] == 99.69

    assert decision["score"] >= 90

    print("PASS | Adaptive Optimization Decision Engine")


if __name__ == "__main__":
    asyncio.run(run())

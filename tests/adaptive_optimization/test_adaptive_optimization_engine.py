import asyncio

from app.core.adaptive_optimization.adaptive_optimization_engine import (
    AdaptiveOptimizationEngine,
)


async def run():

    engine = AdaptiveOptimizationEngine()

    result = await engine.optimize()

    print(result)

    optimization = result["optimization"]

    assert result["status"] == "adaptive_optimization_completed"
    assert optimization["baseline_score"] == 96.0
    assert optimization["improvement_delta"] == 2.22
    assert optimization["optimized_score"] == 98.22
    assert optimization["target_score"] == 105.6
    assert optimization["mode"] == "controlled_optimization"
    assert optimization["recommendation"] == "continue_optimization"
    assert optimization["passed"] is True
    assert optimization["optimized_score"] >= 90

    print("PASS | Adaptive Optimization Engine")


if __name__ == "__main__":
    asyncio.run(run())

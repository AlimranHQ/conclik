import asyncio

from app.core.adaptive_optimization.optimization_gap_analyzer import (
    OptimizationGapAnalyzer,
)


async def run():

    analyzer = OptimizationGapAnalyzer()

    result = await analyzer.analyze()

    print(result)

    analysis = result["analysis"]

    assert result["status"] == "optimization_gap_analyzed"
    assert analysis["optimized_score"] == 98.22
    assert analysis["target_score"] == 105.60
    assert analysis["optimization_gap"] == 7.38
    assert analysis["priority"] == "high"
    assert analysis["recommendation"] == "strengthen_optimization_pipeline"

    print("PASS | Optimization Gap Analyzer")


if __name__ == "__main__":
    asyncio.run(run())

import asyncio

from app.core.execution_monitoring.execution_performance_analyzer import (
    ExecutionPerformanceAnalyzer,
)


async def test_execution_performance_analyzer():
    context = {
        "performance": {"score": 95},
        "optimization": {"score": 96},
        "coordination": {"score": 94},
    }

    analyzer = ExecutionPerformanceAnalyzer()
    result = await analyzer.analyze(context)

    print(result)

    analysis = result["analysis"]

    assert result["status"] == (
        "execution_performance_analyzed"
    )
    assert analysis["performance_score"] == 95.0
    assert analysis["performance_gap"] == 5.0
    assert analysis["efficiency"] == "high"
    assert analysis["recommendation"] == (
        "maintain_execution_efficiency"
    )
    assert analysis["execution_state"] == "execution_started"


if __name__ == "__main__":
    asyncio.run(test_execution_performance_analyzer())
    print("PASS | Execution Performance Analyzer")

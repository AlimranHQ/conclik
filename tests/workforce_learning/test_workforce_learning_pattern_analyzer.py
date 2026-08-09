import asyncio

from app.core.workforce_learning.workforce_learning_pattern_analyzer import (
    WorkforceLearningPatternAnalyzer,
)


async def run():
    analyzer = WorkforceLearningPatternAnalyzer()

    signals = {
        "performance_score": 95.33,
        "reliability_score": 95.33,
        "coordination_score": 95.67,
        "optimization_score": 98.22,
    }

    result = await analyzer.analyze(signals)

    print(result)

    analysis = result["analysis"]

    assert result["status"] == "workforce_learning_patterns_analyzed"
    assert analysis["pattern_score"] == 96.14
    assert analysis["pattern_count"] == 4
    assert "high_performance_pattern" in analysis["patterns"]
    assert "high_reliability_pattern" in analysis["patterns"]
    assert "effective_coordination_pattern" in analysis["patterns"]
    assert "advanced_optimization_pattern" in analysis["patterns"]
    assert analysis["priority"] == "low"
    assert analysis["recommendation"] == "retain_successful_learning_patterns"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Learning Pattern Analyzer")

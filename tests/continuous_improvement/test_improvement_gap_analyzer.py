import asyncio

from app.core.continuous_improvement.improvement_gap_analyzer import (
    ImprovementGapAnalyzer,
)


async def run():

    analyzer = ImprovementGapAnalyzer()

    result = await analyzer.analyze()

    print(result)

    analysis = result["analysis"]

    assert result["status"] == "improvement_gaps_analyzed"
    assert analysis["target_score"] == 96.0
    assert analysis["average_gap"] == 0.98
    assert analysis["largest_gap_area"] == "execution"
    assert analysis["largest_gap"] == 2.22
    assert analysis["priority"] == "low"
    assert analysis["recommendation"] == "maintain_continuous_improvement"

    print("PASS | Improvement Gap Analyzer")


if __name__ == "__main__":
    asyncio.run(run())

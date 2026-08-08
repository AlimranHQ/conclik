import asyncio

from app.core.autonomous_workforce.workforce_capacity_analyzer import (
    WorkforceCapacityAnalyzer,
)


async def run():
    analyzer = WorkforceCapacityAnalyzer()

    result = await analyzer.analyze()

    print(result)

    capacity = result["capacity"]

    assert result["status"] == "workforce_capacity_analyzed"
    assert capacity["target_capacity"] == 500
    assert capacity["capacity_foundation_score"] >= 90
    assert capacity["status"] == "high"
    assert capacity["recommendation"] == "scale_autonomous_workforce"

    print("PASS | Workforce Capacity Analyzer")


if __name__ == "__main__":
    asyncio.run(run())

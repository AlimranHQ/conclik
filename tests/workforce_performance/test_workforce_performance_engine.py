import asyncio

from app.core.workforce_performance.workforce_performance_engine import (
    WorkforcePerformanceEngine,
)


async def run():
    engine = WorkforcePerformanceEngine()

    workers = [
        {"name": "worker_alpha", "performance_score": 94.0},
        {"name": "worker_beta", "performance_score": 97.0},
        {"name": "worker_gamma", "performance_score": 95.0},
    ]

    result = await engine.assess(workers)

    print(result)

    performance = result["performance"]

    assert result["status"] == "workforce_performance_assessed"
    assert performance["worker_count"] == 3
    assert performance["average_score"] == 95.33
    assert performance["mode"] == "workforce_performance_monitoring"
    assert (
        performance["recommendation"]
        == "maintain_workforce_performance"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Performance Engine")

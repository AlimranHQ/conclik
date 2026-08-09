import asyncio

from app.core.workforce_performance.worker_performance_analyzer import (
    WorkerPerformanceAnalyzer,
)


async def run():
    analyzer = WorkerPerformanceAnalyzer()

    workers = [
        {"name": "worker_alpha", "performance_score": 94.0},
        {"name": "worker_beta", "performance_score": 98.0},
        {"name": "worker_gamma", "performance_score": 92.0},
    ]

    result = await analyzer.analyze(workers)

    print(result)

    analysis = result["analysis"]

    assert result["status"] == "worker_performance_analyzed"
    assert analysis["worker_count"] == 3
    assert analysis["top_worker"] == "worker_beta"
    assert analysis["top_score"] == 98.0
    assert analysis["lowest_worker"] == "worker_gamma"
    assert analysis["lowest_score"] == 92.0
    assert analysis["performance_gap"] == 6.0
    assert (
        analysis["recommendation"]
        == "improve_lowest_worker_performance"
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Worker Performance Analyzer")

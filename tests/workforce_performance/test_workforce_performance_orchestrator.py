import asyncio

from app.core.workforce_performance.workforce_performance_orchestrator import (
    WorkforcePerformanceOrchestrator,
)


async def run():
    orchestrator = WorkforcePerformanceOrchestrator()

    workers = [
        {
            "name": "worker_alpha",
            "performance_score": 94.0,
            "success_rate": 96.0,
            "consistency_score": 95.0,
        },
        {
            "name": "worker_beta",
            "performance_score": 98.0,
            "success_rate": 97.0,
            "consistency_score": 99.0,
        },
        {
            "name": "worker_gamma",
            "performance_score": 88.0,
            "success_rate": 90.0,
            "consistency_score": 89.0,
        },
    ]

    result = await orchestrator.run(workers)

    print(result)

    assert result["status"] == "workforce_performance_completed"

    assert (
        result["performance"]["performance"]["worker_count"]
        == 3
    )

    assert (
        result["analysis"]["analysis"]["top_worker"]
        == "worker_beta"
    )

    assert (
        result["reliability"]["reliability"]["average_reliability"]
        == 94.0
    )

    assert (
        result["reassignment"]["reassignment"]["current_worker"]
        == "worker_gamma"
    )

    assert (
        result["reassignment"]["reassignment"]["recommended_worker"]
        == "worker_beta"
    )

    assert (
        result["reassignment"]["reassignment"]["reassignment_required"]
        is True
    )

    assert (
        result["decision"]["decision"]["action"]
        == "execute_worker_reassignment"
    )

    assert (
        result["decision"]["decision"]["status"]
        == "reassignment_authorized"
    )

    print("PASS | Enterprise Workforce Performance Orchestrator")


if __name__ == "__main__":
    asyncio.run(run())

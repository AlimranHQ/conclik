import asyncio

from app.core.workforce_performance.worker_reassignment_engine import (
    WorkerReassignmentEngine,
)


async def run():
    engine = WorkerReassignmentEngine()

    workers = [
        {
            "name": "worker_alpha",
            "performance_score": 94.0,
            "reliability_score": 95.0,
        },
        {
            "name": "worker_beta",
            "performance_score": 98.0,
            "reliability_score": 98.0,
        },
        {
            "name": "worker_gamma",
            "performance_score": 88.0,
            "reliability_score": 89.0,
        },
    ]

    result = await engine.evaluate(workers)

    print(result)

    reassignment = result["reassignment"]

    assert result["status"] == "worker_reassignment_evaluated"
    assert reassignment["worker_count"] == 3
    assert reassignment["current_worker"] == "worker_gamma"
    assert reassignment["recommended_worker"] == "worker_beta"
    assert reassignment["current_score"] == 88.5
    assert reassignment["recommended_score"] == 98.0
    assert reassignment["performance_gap"] == 9.5
    assert reassignment["reassignment_required"] is True
    assert reassignment["mode"] == "performance_based_reassignment"
    assert reassignment["recommendation"] == "reassign_worker_task"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Worker Reassignment Engine")

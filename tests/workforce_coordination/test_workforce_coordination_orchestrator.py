import asyncio

from app.core.workforce_coordination.workforce_coordination_orchestrator import (
    WorkforceCoordinationOrchestrator,
)


async def run():
    orchestrator = WorkforceCoordinationOrchestrator()

    workers = [
        {"name": "worker_alpha", "score": 95.0, "load": 70},
        {"name": "worker_beta", "score": 98.0, "load": 35},
        {"name": "worker_gamma", "score": 94.0, "load": 55},
    ]

    decisions = [
        "execute_strategy_beta",
        "execute_strategy_beta",
        "execute_strategy_gamma",
    ]

    result = await orchestrator.run(
        task="analyze enterprise execution",
        workers=workers,
        decisions=decisions,
    )

    print(result)

    assert result["status"] == "workforce_coordination_completed"

    assert (
        result["coordination"]["coordination"]["worker_count"]
        == 3
    )

    assert (
        result["routing"]["routing"]["selected_worker"]
        == "worker_beta"
    )

    assert (
        result["load_balance"]["load_balance"]["selected_worker"]
        == "worker_beta"
    )

    assert (
        result["conflict"]["resolution"]["selected_decision"]
        == "execute_strategy_beta"
    )

    assert (
        result["decision"]["decision"]["selected_worker"]
        == "worker_beta"
    )

    assert (
        result["decision"]["decision"]["conflict_detected"]
        is True
    )


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Enterprise Workforce Coordination Orchestrator")

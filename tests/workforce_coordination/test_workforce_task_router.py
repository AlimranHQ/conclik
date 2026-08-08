import asyncio

from app.core.workforce_coordination.workforce_task_router import (
    WorkforceTaskRouter,
)


async def run():
    router = WorkforceTaskRouter()

    workers = [
        {"name": "worker_alpha", "score": 95.0},
        {"name": "worker_beta", "score": 98.0},
        {"name": "worker_gamma", "score": 94.0},
    ]

    result = await router.route(
        "analyze enterprise execution",
        workers,
    )

    print(result)

    routing = result["routing"]

    assert result["status"] == "workforce_task_routing_completed"
    assert routing["task"] == "analyze enterprise execution"
    assert routing["selected_worker"] == "worker_beta"
    assert routing["worker_count"] == 3
    assert routing["recommendation"] == "assign_task_to_selected_worker"


if __name__ == "__main__":
    asyncio.run(run())
    print("PASS | Workforce Task Router")

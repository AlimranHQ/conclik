import asyncio

from app.core.strategic_execution.resource_allocation_engine import (
    ResourceAllocationEngine,
)


async def run():

    engine = ResourceAllocationEngine()

    result = await engine.allocate(
        {
            "readiness_score": 95.01,
            "readiness": "high",
        },
        {
            "total": 100,
        },
    )

    print(result)

    assert result["status"] == (
        "resource_allocation_completed"
    )

    allocation = result["allocation"]

    assert allocation["mode"] == (
        "priority_allocation"
    )

    assert allocation["allocation_ratio"] == 0.90

    assert allocation["allocated_resources"] == 90.0

    assert allocation["readiness_score"] == 95.01

    assert allocation["resource_utilization"] == 90.0

    print(
        "PASS | Resource Allocation Engine"
    )


asyncio.run(run())

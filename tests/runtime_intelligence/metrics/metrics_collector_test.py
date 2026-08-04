import asyncio

from app.core.runtime_intelligence.metrics.metrics_collector import (
    metrics_collector,
)


print("=== Runtime Metrics Collector Test ===")


async def main():

    result = await metrics_collector.record(
        {
            "status": "execution_completed",
            "goal": "Build Conclik AI Operating System",
        }
    )

    print(result)

    assert result["status"] == "metrics_recorded"
    assert result["metrics"]["total_runs"] == 1
    assert result["metrics"]["successful_runs"] == 1
    assert result["metrics"]["failed_runs"] == 0

    print("PASS | Runtime Metrics Collector working")


asyncio.run(main())

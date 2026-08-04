import asyncio

from app.core.runtime_stabilization.benchmark.performance_benchmark import (
    performance_benchmark,
)


print("=== Performance Benchmark Test ===")


async def sample_operation():

    await asyncio.sleep(0.01)

    return {
        "status": "success"
    }


async def main():

    result = await performance_benchmark.measure(
        "sample_operation",
        sample_operation(),
    )

    print(result)

    assert result["status"] == "benchmark_completed"
    assert result["operation"] == "sample_operation"
    assert result["result"]["status"] == "success"
    assert result["duration_ms"] >= 0

    print("PASS | Performance Benchmark")


asyncio.run(main())

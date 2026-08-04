"""
Conclik Performance Benchmark V1
"""

import time


class PerformanceBenchmark:

    async def measure(self, operation_name, coroutine):

        start = time.perf_counter()

        result = await coroutine

        end = time.perf_counter()

        duration_ms = round((end - start) * 1000, 3)

        return {
            "status": "benchmark_completed",
            "operation": operation_name,
            "duration_ms": duration_ms,
            "result": result,
        }


performance_benchmark = PerformanceBenchmark()

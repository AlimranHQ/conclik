"""
Conclik Runtime Metrics Collector V1
"""


class MetricsCollector:

    def __init__(self):

        self.metrics = {
            "total_runs": 0,
            "successful_runs": 0,
            "failed_runs": 0,
        }


    async def record(self, runtime_result):

        self.metrics["total_runs"] += 1

        if isinstance(runtime_result, dict):

            status = runtime_result.get(
                "status",
                "unknown"
            )

            if status in (
                "completed",
                "execution_completed",
                "orchestration_completed",
            ):
                self.metrics["successful_runs"] += 1

            else:
                self.metrics["failed_runs"] += 1


        return {
            "status": "metrics_recorded",
            "metrics": self.metrics,
        }


    async def get(self):

        return {
            "status": "metrics_ready",
            "metrics": self.metrics,
        }


metrics_collector = MetricsCollector()

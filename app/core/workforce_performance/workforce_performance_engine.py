class WorkforcePerformanceEngine:

    async def assess(self, workers):
        if not workers:
            return {
                "status": "workforce_performance_assessed",
                "performance": {
                    "worker_count": 0,
                    "average_score": 0.0,
                    "mode": "no_workers",
                    "recommendation": "initialize_workforce"
                }
            }

        scores = [
            worker.get("performance_score", 0)
            for worker in workers
        ]

        average_score = round(sum(scores) / len(scores), 2)

        return {
            "status": "workforce_performance_assessed",
            "performance": {
                "worker_count": len(workers),
                "average_score": average_score,
                "mode": "workforce_performance_monitoring",
                "recommendation": (
                    "maintain_workforce_performance"
                    if average_score >= 90
                    else "improve_workforce_performance"
                )
            }
        }

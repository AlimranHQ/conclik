class WorkerReliabilityScorer:

    async def score(self, workers):
        if not workers:
            return {
                "status": "worker_reliability_scored",
                "reliability": {
                    "worker_count": 0,
                    "average_reliability": 0.0,
                    "mode": "no_workers",
                    "recommendation": "initialize_workforce"
                }
            }

        scored_workers = []

        for worker in workers:
            performance = worker.get("performance_score", 0)
            success_rate = worker.get("success_rate", 0)
            consistency = worker.get("consistency_score", 0)

            reliability = round(
                (
                    performance
                    + success_rate
                    + consistency
                ) / 3,
                2,
            )

            scored_workers.append({
                "name": worker["name"],
                "reliability_score": reliability,
            })

        average_reliability = round(
            sum(
                worker["reliability_score"]
                for worker in scored_workers
            ) / len(scored_workers),
            2,
        )

        return {
            "status": "worker_reliability_scored",
            "reliability": {
                "worker_count": len(scored_workers),
                "average_reliability": average_reliability,
                "workers": scored_workers,
                "mode": "workforce_reliability_monitoring",
                "recommendation": (
                    "maintain_reliable_workforce"
                    if average_reliability >= 90
                    else "improve_workforce_reliability"
                ),
            },
        }

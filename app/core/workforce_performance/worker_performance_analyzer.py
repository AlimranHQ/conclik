class WorkerPerformanceAnalyzer:

    async def analyze(self, workers):
        if not workers:
            return {
                "status": "worker_performance_analyzed",
                "analysis": {
                    "worker_count": 0,
                    "top_worker": None,
                    "lowest_worker": None,
                    "performance_gap": 0.0,
                    "recommendation": "initialize_workforce"
                }
            }

        ranked_workers = sorted(
            workers,
            key=lambda worker: worker.get("performance_score", 0),
            reverse=True,
        )

        top_worker = ranked_workers[0]
        lowest_worker = ranked_workers[-1]

        performance_gap = round(
            top_worker.get("performance_score", 0)
            - lowest_worker.get("performance_score", 0),
            2,
        )

        return {
            "status": "worker_performance_analyzed",
            "analysis": {
                "worker_count": len(workers),
                "top_worker": top_worker["name"],
                "top_score": top_worker.get("performance_score", 0),
                "lowest_worker": lowest_worker["name"],
                "lowest_score": lowest_worker.get("performance_score", 0),
                "performance_gap": performance_gap,
                "recommendation": (
                    "maintain_workforce_balance"
                    if performance_gap <= 5
                    else "improve_lowest_worker_performance"
                ),
            },
        }

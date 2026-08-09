class WorkerReassignmentEngine:

    async def evaluate(self, workers):
        if not workers:
            return {
                "status": "worker_reassignment_evaluated",
                "reassignment": {
                    "worker_count": 0,
                    "reassignment_required": False,
                    "recommendation": "initialize_workforce"
                }
            }

        ranked = sorted(
            workers,
            key=lambda worker: (
                worker.get("performance_score", 0)
                + worker.get("reliability_score", 0)
            ) / 2
        )

        lowest = ranked[0]
        best = ranked[-1]

        lowest_score = round(
            (
                lowest.get("performance_score", 0)
                + lowest.get("reliability_score", 0)
            ) / 2,
            2,
        )

        best_score = round(
            (
                best.get("performance_score", 0)
                + best.get("reliability_score", 0)
            ) / 2,
            2,
        )

        gap = round(best_score - lowest_score, 2)

        reassignment_required = gap >= 5

        return {
            "status": "worker_reassignment_evaluated",
            "reassignment": {
                "worker_count": len(workers),
                "current_worker": lowest["name"],
                "recommended_worker": best["name"],
                "current_score": lowest_score,
                "recommended_score": best_score,
                "performance_gap": gap,
                "reassignment_required": reassignment_required,
                "mode": (
                    "performance_based_reassignment"
                    if reassignment_required
                    else "stable_worker_assignment"
                ),
                "recommendation": (
                    "reassign_worker_task"
                    if reassignment_required
                    else "retain_current_assignment"
                ),
            },
        }

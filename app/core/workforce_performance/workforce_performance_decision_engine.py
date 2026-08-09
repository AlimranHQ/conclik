class WorkforcePerformanceDecisionEngine:

    async def decide(
        self,
        performance,
        analysis,
        reliability,
        reassignment,
    ):
        average_score = performance.get("average_score", 0)
        performance_gap = analysis.get("performance_gap", 0)
        average_reliability = reliability.get("average_reliability", 0)
        reassignment_required = reassignment.get(
            "reassignment_required", False
        )

        decision_score = round(
            (
                average_score
                + average_reliability
                + max(0, 100 - performance_gap)
            ) / 3,
            2,
        )

        if reassignment_required:
            action = "execute_worker_reassignment"
            status = "reassignment_authorized"
            priority = "high"
        elif decision_score >= 90:
            action = "maintain_workforce_performance"
            status = "performance_stable"
            priority = "low"
        else:
            action = "improve_workforce_performance"
            status = "performance_improvement_required"
            priority = "medium"

        return {
            "status": "workforce_performance_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "status": status,
                "priority": priority,
                "average_performance": average_score,
                "performance_gap": performance_gap,
                "average_reliability": average_reliability,
                "reassignment_required": reassignment_required,
            },
        }

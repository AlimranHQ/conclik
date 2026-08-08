class WorkforceCoordinationDecisionEngine:

    async def decide(
        self,
        coordination_score,
        selected_worker,
        selected_load,
        conflict_detected,
    ):
        score = round(
            (
                coordination_score
                + max(0, 100 - selected_load)
                + (100 if not conflict_detected else 90)
            ) / 3,
            2,
        )

        if score >= 90 and selected_worker and not conflict_detected:
            action = "authorize_coordinated_execution"
            status = "coordination_authorized"
            priority = "high"
        elif score >= 80 and selected_worker:
            action = "execute_with_coordination_monitoring"
            status = "coordination_monitored"
            priority = "medium"
        else:
            action = "hold_workforce_execution"
            status = "coordination_blocked"
            priority = "critical"

        return {
            "status": "workforce_coordination_decision_ready",
            "decision": {
                "score": score,
                "action": action,
                "status": status,
                "priority": priority,
                "selected_worker": selected_worker,
                "selected_load": selected_load,
                "conflict_detected": conflict_detected,
            },
        }

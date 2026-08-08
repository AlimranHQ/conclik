class WorkforceConflictResolver:

    async def resolve(self, decisions):
        if not decisions:
            return {
                "status": "workforce_conflict_resolved",
                "resolution": {
                    "conflict_detected": False,
                    "decision_count": 0,
                    "selected_decision": None,
                    "mode": "no_conflict",
                    "recommendation": "continue_execution"
                }
            }

        unique_decisions = list(dict.fromkeys(decisions))
        conflict_detected = len(unique_decisions) > 1

        selected_decision = unique_decisions[0]

        if conflict_detected:
            selected_decision = max(
                unique_decisions,
                key=lambda decision: decisions.count(decision)
            )

        return {
            "status": "workforce_conflict_resolved",
            "resolution": {
                "conflict_detected": conflict_detected,
                "decision_count": len(decisions),
                "selected_decision": selected_decision,
                "mode": (
                    "majority_conflict_resolution"
                    if conflict_detected
                    else "consensus_execution"
                ),
                "recommendation": (
                    "execute_resolved_decision"
                    if conflict_detected
                    else "continue_execution"
                )
            }
        }

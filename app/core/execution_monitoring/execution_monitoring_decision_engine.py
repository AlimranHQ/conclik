class ExecutionMonitoringDecisionEngine:

    async def decide(self, context):
        monitoring_score = context.get("monitoring", {}).get("score", 0)
        performance_score = context.get("performance", {}).get("score", 0)
        deviation = context.get("deviation", {}).get("deviation", 0)
        health_score = context.get("health", {}).get("health_score", 0)

        decision_score = round(
            (
                monitoring_score
                + performance_score
                + health_score
                + (100 - deviation)
            ) / 4,
            2,
        )

        if decision_score >= 95 and deviation <= 5:
            action = "continue_execution"
            status = "execution_monitoring_approved"
            priority = "low"
        elif decision_score >= 90:
            action = "continue_with_enhanced_monitoring"
            status = "enhanced_monitoring_required"
            priority = "medium"
        elif decision_score >= 80:
            action = "trigger_execution_review"
            status = "execution_review_required"
            priority = "high"
        else:
            action = "pause_execution"
            status = "execution_pause_required"
            priority = "critical"

        return {
            "status": "execution_monitoring_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "status": status,
                "priority": priority,
                "monitoring_score": monitoring_score,
                "performance_score": performance_score,
                "health_score": health_score,
                "deviation": deviation,
                "execution_state": "execution_started",
            },
        }

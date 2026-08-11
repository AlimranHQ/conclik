class ExecutionDeviationDetector:

    async def detect(self, context):
        expected_score = context.get("expected", {}).get("score", 95)
        actual_score = context.get("performance", {}).get("score", 0)

        deviation = round(abs(expected_score - actual_score), 2)

        if deviation <= 3:
            severity = "low"
            recommendation = "continue_execution"
        elif deviation <= 7:
            severity = "medium"
            recommendation = "increase_execution_monitoring"
        else:
            severity = "high"
            recommendation = "trigger_execution_review"

        return {
            "status": "execution_deviation_detected",
            "deviation": {
                "expected_score": expected_score,
                "actual_score": actual_score,
                "deviation": deviation,
                "severity": severity,
                "recommendation": recommendation,
                "execution_state": "execution_started",
            },
        }

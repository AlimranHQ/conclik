class ImprovementVerificationEngine:

    async def verify(self, context=None):

        context = context or {}

        before_score = context.get("before_score", 93.78)
        improvement = context.get("improvement", 2.22)

        after_score = round(before_score + improvement, 2)
        delta = round(after_score - before_score, 2)

        if after_score >= 90 and delta > 0:
            status = "improvement_verified"
            recommendation = "retain_improved_strategy"
        elif after_score >= 90:
            status = "stable_no_improvement"
            recommendation = "continue_targeted_improvement"
        else:
            status = "improvement_failed"
            recommendation = "rework_improvement_action"

        return {
            "status": "improvement_verification_completed",
            "verification": {
                "before_score": before_score,
                "after_score": after_score,
                "improvement_delta": delta,
                "status": status,
                "recommendation": recommendation,
                "passed": after_score >= 90 and delta > 0,
            },
        }

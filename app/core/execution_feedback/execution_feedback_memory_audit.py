from app.core.execution_feedback.execution_feedback_memory_governance import ExecutionFeedbackMemoryGovernance


class ExecutionFeedbackMemoryAudit:
    BENCHMARK_MIN = 90
    BENCHMARK_MAX = 100

    def audit(self, governance_result):
        governance_result = governance_result or {}

        if "memory_governance" not in governance_result:
            governance_result = ExecutionFeedbackMemoryGovernance().govern(
                governance_result.get("memory", {})
            )
        governance_result = governance_result or {}
        governance = governance_result.get("memory_governance", {})

        raw_score = governance.get("score", 0)
        try:
            score = float(raw_score)
        except (TypeError, ValueError):
            score = 0

        score = min(self.BENCHMARK_MAX, score)

        if score >= self.BENCHMARK_MIN:
            signal = "audit_approved"
            recommendation = "retain_audited_memory"
        else:
            signal = "audit_review_required"
            recommendation = "review_audited_memory"

        return {
            "status": "execution_feedback_memory_audit_completed",
            "memory_audit": {
                "score": score,
                "signal": signal,
                "recommendation": recommendation,
                "benchmark": {
                    "minimum": self.BENCHMARK_MIN,
                    "maximum": self.BENCHMARK_MAX,
                },
                "governance": governance,
            },
        }

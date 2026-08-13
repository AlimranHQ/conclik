from app.core.execution_feedback.execution_feedback_memory_governance import (
    ExecutionFeedbackMemoryGovernance,
)
from app.core.execution_feedback.execution_feedback_memory_audit import (
    ExecutionFeedbackMemoryAudit,
)
from app.core.execution_feedback.execution_feedback_memory_integrity import (
    ExecutionFeedbackMemoryIntegrity,
)


class ExecutionFeedbackMemoryVerification:
    BENCHMARK_MIN = 90
    BENCHMARK_MAX = 100
    IMPROVEMENT_FACTOR = 1.10

    def __init__(self):
        self.governance = ExecutionFeedbackMemoryGovernance()
        self.audit = ExecutionFeedbackMemoryAudit()
        self.integrity = ExecutionFeedbackMemoryIntegrity()

    def verify(self, experience=None):
        experience = experience or {}

        governance_result = self.governance.govern(experience)
        audit_result = self.audit.audit(governance_result)
        integrity_result = self.integrity.assess(experience)

        governance_score = governance_result.get(
            "memory_governance", {}
        ).get("score", 0)

        audit_score = audit_result.get(
            "memory_audit", {}
        ).get("score", 0)

        integrity_score = integrity_result.get(
            "memory_integrity", {}
        ).get("score", 0)

        verification_score = min(
            self.BENCHMARK_MAX,
            round(
                (
                    (governance_score + audit_score + integrity_score)
                    / 3
                )
                * self.IMPROVEMENT_FACTOR,
                2,
            ),
        )

        if (
            governance_score < self.BENCHMARK_MIN
            or audit_score < self.BENCHMARK_MIN
            or integrity_score < self.BENCHMARK_MIN
        ):
            signal = "verification_rejected"
            recommendation = "repair_memory_before_verification"
        else:
            signal = "verification_approved"
            recommendation = "retain_verified_memory"

        return {
            "status": "execution_feedback_memory_verification_completed",
            "memory_verification": {
                "score": verification_score,
                "signal": signal,
                "recommendation": recommendation,
                "benchmark": {
                    "minimum": self.BENCHMARK_MIN,
                    "maximum": self.BENCHMARK_MAX,
                },
                "governance": governance_result,
                "audit": audit_result,
                "integrity": integrity_result,
            },
        }

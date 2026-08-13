from app.core.execution_feedback.execution_feedback_memory_governance import (
    ExecutionFeedbackMemoryGovernance,
)
from app.core.execution_feedback.execution_feedback_memory_audit import (
    ExecutionFeedbackMemoryAudit,
)


class ExecutionFeedbackMemoryIntegrity:

    def __init__(self):
        self.governance = ExecutionFeedbackMemoryGovernance()
        self.audit = ExecutionFeedbackMemoryAudit()

    def assess(self, experience=None):
        experience = experience or {}

        governance_result = self.governance.govern(experience)
        governance_score = governance_result.get(
            "memory_governance", {}
        ).get("score", 0)

        audit_result = self.audit.audit(governance_result)
        audit_score = audit_result.get(
            "memory_audit", {}
        ).get("score", 0)

        integrity_score = min(
            100,
            round(((governance_score + audit_score) / 2) * 1.10, 2),
        )

        if governance_score < 90 or audit_score < 90:
            return {
                "status": "execution_feedback_memory_integrity_completed",
                "memory_integrity": {
                    "score": integrity_score,
                    "signal": "integrity_rejected",
                    "recommendation": "repair_memory_integrity",
                    "benchmark": {
                        "minimum": 90,
                        "maximum": 100,
                    },
                    "governance": governance_result,
                    "audit": audit_result,
                },
            }

        return {
            "status": "execution_feedback_memory_integrity_completed",
            "memory_integrity": {
                "score": integrity_score,
                "signal": "integrity_approved",
                "recommendation": "retain_verified_memory",
                "benchmark": {
                    "minimum": 90,
                    "maximum": 100,
                },
                "governance": governance_result,
                "audit": audit_result,
            },
        }

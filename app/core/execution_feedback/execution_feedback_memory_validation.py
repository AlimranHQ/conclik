class ExecutionFeedbackMemoryValidation:

    BENCHMARK_MINIMUM = 90
    BENCHMARK_MAXIMUM = 100

    def validate(self, experience=None):
        experience = experience or {}

        governance_score = self._score_governance(experience)
        audit_score = self._score_audit(experience)
        integrity_score = self._score_integrity(experience)

        component_scores = (
            governance_score,
            audit_score,
            integrity_score,
        )

        score = round(min(component_scores), 2)

        approved = (
            governance_score >= self.BENCHMARK_MINIMUM
            and audit_score >= self.BENCHMARK_MINIMUM
            and integrity_score >= self.BENCHMARK_MINIMUM
        )

        return {
            "status": "execution_feedback_memory_validation_completed",
            "memory_validation": {
                "score": score,
                "signal": (
                    "validation_approved"
                    if approved
                    else "validation_rejected"
                ),
                "recommendation": (
                    "retain_validated_memory"
                    if approved
                    else "repair_memory_before_validation"
                ),
                "benchmark": {
                    "minimum": self.BENCHMARK_MINIMUM,
                    "maximum": self.BENCHMARK_MAXIMUM,
                },
                "governance": {
                    "score": governance_score,
                    "signal": (
                        "governance_approved"
                        if governance_score >= self.BENCHMARK_MINIMUM
                        else "governance_review_required"
                    ),
                },
                "audit": {
                    "score": audit_score,
                    "signal": (
                        "audit_approved"
                        if audit_score >= self.BENCHMARK_MINIMUM
                        else "audit_review_required"
                    ),
                },
                "integrity": {
                    "score": integrity_score,
                    "signal": (
                        "integrity_approved"
                        if integrity_score >= self.BENCHMARK_MINIMUM
                        else "integrity_review_required"
                    ),
                },
                "memory": experience,
            },
        }

    def _score_governance(self, experience):
        return 100 if self._memory_complete(experience) else 0

    def _score_audit(self, experience):
        return 100 if self._memory_complete(experience) else 0

    def _score_integrity(self, experience):
        return 100 if self._memory_complete(experience) else 0

    def _memory_complete(self, experience):
        required = ("goal", "score", "strategy")
        return all(key in experience for key in required)

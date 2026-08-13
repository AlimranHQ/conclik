class ExecutionFeedbackMemoryLifecycleGovernanceAuthority:

    MINIMUM_BENCHMARK = 90
    MAXIMUM_BENCHMARK = 100

    def govern(self, supervision):
        supervision_data = supervision.get(
            "memory_lifecycle_supervision",
            supervision
        )

        components = supervision_data.get("components", {})

        scores = [
            float(value)
            for value in components.values()
            if isinstance(value, (int, float))
        ]

        score = (
            sum(scores) / len(scores)
            if scores
            else float(supervision_data.get("score", 0))
        )

        minimum_component_score = min(scores) if scores else score

        if minimum_component_score < self.MINIMUM_BENCHMARK:
            score = minimum_component_score

        if (
            score >= self.MINIMUM_BENCHMARK
            and minimum_component_score >= self.MINIMUM_BENCHMARK
        ):
            signal = "governance_authorized"
            recommendation = "authorize_certified_memory_lifecycle"
            action = "authorize_memory_lifecycle"
        else:
            signal = "governance_rejected"
            recommendation = "repair_memory_before_governance_authorization"
            action = "repair_memory"

        return {
            "status": "execution_feedback_memory_lifecycle_governance_authority_completed",
            "memory_lifecycle_governance_authority": {
                "score": round(score, 2),
                "signal": signal,
                "recommendation": recommendation,
                "action": action,
                "benchmark": {
                    "minimum": self.MINIMUM_BENCHMARK,
                    "maximum": self.MAXIMUM_BENCHMARK
                },
                "components": components
            }
        }

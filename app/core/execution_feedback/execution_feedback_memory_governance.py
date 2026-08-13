class ExecutionFeedbackMemoryGovernance:

    BENCHMARK_MIN = 90
    BENCHMARK_MAX = 100

    def govern(self, memory):
        memory = memory or {}

        raw_score = memory.get("score", 0)

        try:
            score = float(raw_score)
        except (TypeError, ValueError):
            score = 0

        score = min(self.BENCHMARK_MAX, score)

        if score >= self.BENCHMARK_MIN:
            signal = "governance_approved"
            recommendation = "retain_memory"
        else:
            signal = "governance_review_required"
            recommendation = "review_memory"

        return {
            "status": "execution_feedback_memory_governance_completed",
            "memory_governance": {
                "score": score,
                "signal": signal,
                "recommendation": recommendation,
                "benchmark": {
                    "minimum": self.BENCHMARK_MIN,
                    "maximum": self.BENCHMARK_MAX,
                },
                "memory": memory,
            },
        }

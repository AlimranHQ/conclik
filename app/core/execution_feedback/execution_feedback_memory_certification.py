class ExecutionFeedbackMemoryCertification:

    BENCHMARK_MIN = 90
    BENCHMARK_MAX = 100

    def certify(self, memory):
        governance = memory.get("governance", {})
        audit = memory.get("audit", {})
        integrity = memory.get("integrity", {})
        verification = memory.get("verification", {})
        validation = memory.get("validation", {})

        scores = [
            governance.get("score", 0),
            audit.get("score", 0),
            integrity.get("score", 0),
            verification.get("score", 0),
            validation.get("score", 0),
        ]

        score = min(scores)

        if score >= self.BENCHMARK_MIN:
            signal = "certification_approved"
            recommendation = "certify_and_retain_memory"
        else:
            signal = "certification_rejected"
            recommendation = "repair_memory_before_certification"

        return {
            "status": "execution_feedback_memory_certification_completed",
            "memory_certification": {
                "score": score,
                "signal": signal,
                "recommendation": recommendation,
                "benchmark": {
                    "minimum": self.BENCHMARK_MIN,
                    "maximum": self.BENCHMARK_MAX,
                },
                "components": {
                    "governance": governance.get("score", 0),
                    "audit": audit.get("score", 0),
                    "integrity": integrity.get("score", 0),
                    "verification": verification.get("score", 0),
                    "validation": validation.get("score", 0),
                },
                "memory": {
                    "goal": memory.get("goal"),
                    "score": memory.get("score"),
                    "strategy": memory.get("strategy"),
                },
            },
        }

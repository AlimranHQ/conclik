class WorkforceGovernanceEngine:

    def __init__(self):
        self.status = "initialized"

    async def evaluate(self, evolution_result=None):
        evolution_result = evolution_result or {}

        orchestration = evolution_result.get("orchestration", {})
        score = orchestration.get(
            "score",
            evolution_result.get("score", 0)
        )

        if not isinstance(score, (int, float)):
            score = 0

        score = float(score)

        if score >= 95:
            confidence = 98.0
            risk = "low"
            decision = "approve"
        elif score >= 90:
            confidence = 92.0
            risk = "moderate"
            decision = "approve_with_monitoring"
        else:
            confidence = max(0.0, score)
            risk = "high"
            decision = "rework"

        governance_score = round(
            (score + confidence) / 2,
            2
        )

        self.status = "governance_evaluated"

        return {
            "status": self.status,
            "governance": {
                "score": governance_score,
                "evolution_score": score,
                "confidence": confidence,
                "risk": risk,
                "decision": decision,
                "approved": decision in (
                    "approve",
                    "approve_with_monitoring",
                ),
            },
        }

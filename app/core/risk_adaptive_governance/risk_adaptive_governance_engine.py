class RiskAdaptiveGovernanceEngine:

    def __init__(self):
        self.status = "initialized"

    async def evaluate(self, governance_result=None):
        governance_result = governance_result or {}

        governance = governance_result.get("governance")

        if governance is None:
            governance = governance_result.get("runtime")

        if governance is None:
            governance = governance_result

        score = governance.get("score", 0)
        confidence = governance.get("confidence", 0)
        risk = governance.get("risk", "high")
        approved = governance.get("approved", False)

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        if risk == "low" and confidence >= 95 and score >= 95:
            control_level = "light"
            adaptive_action = "proceed_with_monitoring"
        elif risk in ("low", "moderate") and confidence >= 90 and score >= 90:
            control_level = "standard"
            adaptive_action = "proceed_with_controlled_execution"
        else:
            control_level = "strict"
            adaptive_action = "hold_for_reassessment"

        adaptive_score = round(
            (score * 0.6) +
            (confidence * 0.4),
            2
        )

        if not approved:
            control_level = "strict"
            adaptive_action = "hold_for_reassessment"

        self.status = "risk_adaptive_governance_evaluated"

        return {
            "status": self.status,
            "adaptive_governance": {
                "score": adaptive_score,
                "governance_score": score,
                "confidence": confidence,
                "risk": risk,
                "control_level": control_level,
                "adaptive_action": adaptive_action,
                "approved": approved,
                "execution_ready": (
                    approved
                    and adaptive_score >= 90
                    and adaptive_action != "hold_for_reassessment"
                ),
            },
        }

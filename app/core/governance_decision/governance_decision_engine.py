class GovernanceDecisionEngine:

    def __init__(self):
        self.status = "initialized"

    async def decide(self, orchestration_result=None):
        orchestration_result = orchestration_result or {}

        runtime = orchestration_result.get(
            "runtime",
            orchestration_result
        )

        score = runtime.get("score", 0)
        confidence = runtime.get("confidence", 0)
        risk = runtime.get("risk", "high")
        strategy = runtime.get(
            "selected_strategy",
            "strict_reassessment"
        )
        strategy_ready = runtime.get("strategy_ready", False)

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        if (
            score >= 95
            and confidence >= 95
            and risk == "low"
            and strategy_ready
        ):
            decision = "approve"
            action = "authorize_governance_strategy"
            decision_score = round(
                score * 0.55
                + confidence * 0.25
                + 100.0 * 0.20,
                2,
            )

        elif (
            score >= 90
            and confidence >= 90
            and risk in ("low", "moderate")
            and strategy_ready
        ):
            decision = "approve"
            action = "proceed_with_monitoring"
            decision_score = round(
                score * 0.50
                + confidence * 0.30
                + 90.0 * 0.20,
                2,
            )

        elif risk == "high":
            decision = "escalate"
            action = "escalate_for_governance_review"
            decision_score = round(
                score * 0.45
                + confidence * 0.25
                + 60.0 * 0.30,
                2,
            )

        else:
            decision = "hold"
            action = "hold_for_reassessment"
            decision_score = round(
                score * 0.50
                + confidence * 0.25
                + 75.0 * 0.25,
                2,
            )

        approved = decision == "approve"

        self.status = "governance_decision_evaluated"

        return {
            "status": self.status,
            "decision": {
                "score": decision_score,
                "confidence": confidence,
                "risk": risk,
                "strategy": strategy,
                "decision": decision,
                "action": action,
                "strategy_ready": strategy_ready,
                "approved": approved,
                "decision_ready": decision_score >= 90,
            },
        }

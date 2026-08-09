class GovernanceAuthorizationEngine:

    def __init__(self):
        self.status = "initialized"

    async def authorize(self, decision_result=None):
        decision_result = decision_result or {}

        decision = decision_result.get(
            "decision",
            decision_result.get("runtime", decision_result)
        )

        score = decision.get("score", 0)
        confidence = decision.get("confidence", 0)
        risk = decision.get("risk", "high")
        strategy = decision.get(
            "strategy",
            "strict_reassessment"
        )
        decision_state = decision.get(
            "state",
            "governance_reassessment_required"
        )
        approved = decision.get("approved", False)
        decision_ready = decision.get("decision_ready", False)

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        authorization_score = round(
            score * 0.50
            + confidence * 0.25
            + (100.0 if approved else 60.0) * 0.15
            + (100.0 if risk == "low" else 70.0) * 0.10,
            2,
        )

        if (
            authorization_score >= 90
            and confidence >= 90
            and risk == "low"
            and approved
            and decision_ready
            and decision_state == "governance_authorized"
        ):
            authorization = "authorize"
            action = "authorize_execution"
            execution_authorized = True

        elif risk == "high":
            authorization = "deny"
            action = "block_execution"
            execution_authorized = False

        else:
            authorization = "hold"
            action = "hold_execution_for_reassessment"
            execution_authorized = False

        self.status = "governance_authorization_evaluated"

        return {
            "status": self.status,
            "authorization": {
                "score": authorization_score,
                "confidence": confidence,
                "risk": risk,
                "strategy": strategy,
                "authorization": authorization,
                "action": action,
                "approved": approved,
                "decision_ready": decision_ready,
                "execution_authorized": execution_authorized,
                "authorization_ready": (
                    authorization_score >= 90
                    and execution_authorized
                ),
            },
        }

class GovernanceExecutionGateEngine:

    def __init__(self):
        self.status = "initialized"

    async def evaluate(self, authorization_result=None):
        authorization_result = authorization_result or {}

        if not isinstance(authorization_result, dict):
            authorization_result = {}

        runtime = authorization_result.get("runtime")
        wrapped_authorization = authorization_result.get("authorization")

        if isinstance(runtime, dict):
            authorization = runtime
        elif isinstance(wrapped_authorization, dict):
            authorization = wrapped_authorization
        else:
            authorization = authorization_result

        if not isinstance(authorization, dict):
            authorization = {}

        score = authorization.get("score", 0)
        confidence = authorization.get("confidence", 0)
        risk = authorization.get("risk", "high")
        strategy = authorization.get(
            "strategy",
            "strict_reassessment",
        )

        authorization_state = authorization.get(
            "state",
            "authorization_reassessment_required",
        )

        authorized = authorization.get(
            "execution_authorized",
            False,
        )

        authorization_ready = authorization.get(
            "authorization_ready",
            False,
        )

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        gate_score = round(
            score * 0.50
            + confidence * 0.25
            + (100.0 if authorized else 60.0) * 0.15
            + (100.0 if risk == "low" else 70.0) * 0.10,
            2,
        )

        if (
            gate_score >= 90
            and confidence >= 90
            and risk == "low"
            and authorized
            and authorization_ready
            and authorization_state == "execution_authorized"
        ):
            gate = "open"
            action = "permit_execution"
            execution_permitted = True

        elif risk == "high":
            gate = "blocked"
            action = "block_execution"
            execution_permitted = False

        else:
            gate = "hold"
            action = "hold_execution_for_reassessment"
            execution_permitted = False

        self.status = "governance_execution_gate_evaluated"

        return {
            "status": self.status,
            "execution_gate": {
                "score": gate_score,
                "confidence": confidence,
                "risk": risk,
                "strategy": strategy,
                "gate": gate,
                "action": action,
                "authorized": authorized,
                "authorization_ready": authorization_ready,
                "execution_permitted": execution_permitted,
                "gate_ready": (
                    gate_score >= 90
                    and execution_permitted
                ),
            },
        }

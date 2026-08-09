from app.core.governance_decision.governance_decision_runtime import (
    GovernanceDecisionRuntime,
)
from app.core.governance_authorization.governance_authorization_engine import (
    GovernanceAuthorizationEngine,
)


class GovernanceAuthorizationRuntime:

    async def run(self, context=None):
        context = context or {}

        decision_runtime = GovernanceDecisionRuntime()
        authorization_engine = GovernanceAuthorizationEngine()

        decision_result = await decision_runtime.run(context)

        authorization_result = await authorization_engine.authorize(
            decision_result
        )

        authorization = authorization_result["authorization"]

        if authorization["authorization_ready"]:
            state = "execution_authorized"
            next_action = "authorize_execution"
        elif authorization["risk"] == "high":
            state = "execution_blocked"
            next_action = "block_execution"
        else:
            state = "authorization_reassessment_required"
            next_action = "hold_execution_for_reassessment"

        return {
            "status": "governance_authorization_runtime_ready",
            "runtime": {
                "score": authorization["score"],
                "confidence": authorization["confidence"],
                "risk": authorization["risk"],
                "strategy": authorization["strategy"],
                "authorization": authorization["authorization"],
                "action": authorization["action"],
                "state": state,
                "next_action": next_action,
                "approved": authorization["approved"],
                "execution_authorized": authorization[
                    "execution_authorized"
                ],
                "authorization_ready": authorization[
                    "authorization_ready"
                ],
                "decision": decision_result,
            },
        }

from app.core.governance_orchestration.governance_orchestration_runtime import (
    GovernanceOrchestrationRuntime,
)
from app.core.governance_decision.governance_decision_engine import (
    GovernanceDecisionEngine,
)


class GovernanceDecisionRuntime:

    def __init__(self):
        self.orchestration_runtime = GovernanceOrchestrationRuntime()
        self.decision_engine = GovernanceDecisionEngine()

    async def run(self, context=None):
        orchestration_result = await self.orchestration_runtime.run(context)

        decision_result = await self.decision_engine.decide(
            orchestration_result["runtime"]
        )

        decision = decision_result["decision"]

        if decision["decision_ready"] and decision["approved"]:
            state = "governance_authorized"
            next_action = decision["action"]
        elif decision["decision"] == "escalate":
            state = "governance_escalation_required"
            next_action = decision["action"]
        else:
            state = "governance_reassessment_required"
            next_action = decision["action"]

        return {
            "status": "governance_decision_runtime_ready",
            "runtime": {
                "score": decision["score"],
                "confidence": decision["confidence"],
                "risk": decision["risk"],
                "strategy": decision["strategy"],
                "decision": decision["decision"],
                "action": decision["action"],
                "state": state,
                "next_action": next_action,
                "approved": decision["approved"],
                "decision_ready": decision["decision_ready"],
                "orchestration": orchestration_result,
            },
        }

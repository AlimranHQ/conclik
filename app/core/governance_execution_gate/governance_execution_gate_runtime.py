from app.core.governance_authorization.governance_authorization_runtime import (
    GovernanceAuthorizationRuntime,
)
from app.core.governance_execution_gate.governance_execution_gate_engine import (
    GovernanceExecutionGateEngine,
)


class GovernanceExecutionGateRuntime:

    async def run(self, context=None):
        context = context or {}

        authorization_runtime = GovernanceAuthorizationRuntime()
        gate_engine = GovernanceExecutionGateEngine()

        authorization_result = await authorization_runtime.run(context)

        gate_result = await gate_engine.evaluate(
            authorization_result["runtime"]
        )

        gate = gate_result["execution_gate"]

        if gate["gate_ready"] and gate["execution_permitted"]:
            state = "execution_gate_open"
            next_action = "permit_execution"
        elif gate["risk"] == "high":
            state = "execution_gate_blocked"
            next_action = "block_execution"
        else:
            state = "execution_gate_hold"
            next_action = "hold_execution_for_reassessment"

        return {
            "status": "governance_execution_gate_runtime_ready",
            "runtime": {
                "score": gate["score"],
                "confidence": gate["confidence"],
                "risk": gate["risk"],
                "strategy": gate["strategy"],
                "gate": gate["gate"],
                "action": gate["action"],
                "state": state,
                "next_action": next_action,
                "authorized": gate["authorized"],
                "authorization_ready": gate["authorization_ready"],
                "execution_permitted": gate["execution_permitted"],
                "gate_ready": gate["gate_ready"],
                "authorization": authorization_result,
            },
        }

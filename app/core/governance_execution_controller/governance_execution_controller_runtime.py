from app.core.governance_execution_gate.governance_execution_gate_runtime import (
    GovernanceExecutionGateRuntime,
)
from app.core.governance_execution_controller.governance_execution_controller_engine import (
    GovernanceExecutionControllerEngine,
)


class GovernanceExecutionControllerRuntime:

    async def run(self, context=None):
        context = context or {}

        gate_runtime = GovernanceExecutionGateRuntime()
        controller_engine = GovernanceExecutionControllerEngine()

        gate_result = await gate_runtime.run(context)
        controller_result = await controller_engine.evaluate(
            gate_result
        )

        controller = controller_result["execution_controller"]

        if controller["controller_ready"]:
            state = "execution_started"
            next_action = "monitor_execution"
        elif controller["risk"] == "high":
            state = "execution_blocked"
            next_action = "hold_execution"
        else:
            state = "execution_reassessment_required"
            next_action = "reassess_execution"

        return {
            "status": "governance_execution_controller_runtime_ready",
            "runtime": {
                "score": controller["score"],
                "confidence": controller["confidence"],
                "risk": controller["risk"],
                "strategy": controller["strategy"],
                "controller": controller["controller"],
                "action": controller["action"],
                "state": state,
                "next_action": next_action,
                "authorized": controller["authorized"],
                "execution_permitted": controller["execution_permitted"],
                "execution_started": controller["execution_started"],
                "controller_ready": controller["controller_ready"],
                "gate": gate_result,
            },
        }

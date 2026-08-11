class GovernanceExecutionControllerEngine:

    def __init__(self):
        self.status = "initialized"

    async def evaluate(self, gate_result=None):
        gate_result = gate_result or {}

        if not isinstance(gate_result, dict):
            gate_result = {}

        runtime = gate_result.get("runtime")
        if isinstance(runtime, dict):
            gate = runtime
        else:
            wrapped_gate = gate_result.get("execution_gate")
            if isinstance(wrapped_gate, dict):
                gate = wrapped_gate
            else:
                gate = gate_result

        score = gate.get("score", 0)
        confidence = gate.get("confidence", 0)
        risk = gate.get("risk", "high")
        strategy = gate.get("strategy", "strict_reassessment")
        gate_state = gate.get("state", "execution_gate_blocked")
        execution_gate = gate.get("gate", "blocked")
        execution_permitted = gate.get("execution_permitted", False)
        gate_ready = gate.get("gate_ready", False)
        authorized = gate.get("authorized", False)

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        controller_score = round(
            score * 0.50
            + confidence * 0.25
            + (100.0 if execution_permitted else 60.0) * 0.15
            + (100.0 if authorized else 60.0) * 0.10,
            2,
        )

        if (
            controller_score >= 90
            and confidence >= 90
            and risk == "low"
            and execution_gate == "open"
            and execution_permitted
            and gate_ready
            and authorized
            and gate_state == "execution_gate_open"
        ):
            controller = "execute"
            action = "start_execution"
            state = "execution_started"
            next_action = "monitor_execution"
            execution_started = True

        elif risk == "high" or not execution_permitted:
            controller = "block"
            action = "block_execution"
            state = "execution_blocked"
            next_action = "hold_execution"
            execution_started = False

        else:
            controller = "hold"
            action = "hold_execution"
            state = "execution_reassessment_required"
            next_action = "reassess_execution"
            execution_started = False

        self.status = "governance_execution_controller_evaluated"

        return {
            "status": self.status,
            "execution_controller": {
                "score": controller_score,
                "confidence": confidence,
                "risk": risk,
                "strategy": strategy,
                "controller": controller,
                "action": action,
                "state": state,
                "next_action": next_action,
                "authorized": authorized,
                "execution_permitted": execution_permitted,
                "execution_started": execution_started,
                "controller_ready": (
                    controller_score >= 90
                    and execution_started
                ),
            },
        }

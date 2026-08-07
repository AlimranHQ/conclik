class ExecutionSupervisor:

    def __init__(self):
        self.executions = []

    def supervise(self, execution):

        state = execution.get("state", "unknown")

        if state == "autonomous_execution_started":
            status = "running"
            action = "continue_execution"
        else:
            status = "needs_attention"
            action = "replan"

        supervision = {
            "strategy": execution.get("strategy"),
            "status": status,
            "action": action,
            "supervised": True
        }

        self.executions.append(supervision)

        return {
            "status": "execution_supervision_completed",
            "supervision": supervision,
            "count": len(self.executions)
        }

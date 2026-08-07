class AutonomousExecutionMonitor:

    def __init__(self):
        self.executions = []


    def update(self, autonomy, state):

        execution = {
            "autonomy": autonomy,
            "state": state,
            "successful": state == "completed"
        }

        self.executions.append(execution)

        return {
            "status": "autonomous_execution_updated",
            "execution": execution,
            "count": len(self.executions)
        }


    def list_executions(self):

        return {
            "status": "autonomous_executions_available",
            "executions": self.executions,
            "count": len(self.executions)
        }

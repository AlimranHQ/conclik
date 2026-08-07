class WorkflowExecutionMonitor:

    def __init__(self):
        self.executions = []


    def update(self, workflow, status):

        execution = {
            "workflow": workflow,
            "status": status,
            "completed": status == "completed"
        }

        self.executions.append(execution)

        return {
            "status": "workflow_execution_updated",
            "execution": execution,
            "count": len(self.executions)
        }


    def list_executions(self):

        return {
            "status": "workflow_executions_available",
            "executions": self.executions,
            "count": len(self.executions)
        }

class TaskExecutionMonitor:

    def __init__(self):
        self.executions = []


    def update(self, task, state):

        execution = {
            "task": task,
            "state": state,
            "completed": state == "completed"
        }

        self.executions.append(execution)

        return {
            "status": "task_execution_updated",
            "execution": execution,
            "count": len(self.executions)
        }


    def list_executions(self):

        return {
            "status": "task_executions_available",
            "executions": self.executions,
            "count": len(self.executions)
        }

class DynamicTaskExecutor:

    def __init__(self):
        self.executed_tasks = []


    def execute(self, goal, task):

        result = {
            "goal": goal,
            "task": task,
            "status": "completed"
        }

        self.executed_tasks.append(result)

        return {
            "status": "task_executed",
            "result": result,
            "count": len(self.executed_tasks)
        }


    def list_executions(self):

        return {
            "status": "executions_available",
            "executions": self.executed_tasks,
            "count": len(self.executed_tasks)
        }

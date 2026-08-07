class WorkflowExecutor:

    def execute(self, workflow):

        completed_steps = []

        for action in workflow["actions"]:
            completed_steps.append(action)

        return {
            "status": "workflow_executed",
            "workflow": workflow["name"],
            "completed_steps": completed_steps,
            "total_steps": len(completed_steps),
            "success": True
        }

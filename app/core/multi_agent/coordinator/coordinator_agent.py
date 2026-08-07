class CoordinatorAgent:

    def assign(self, task, target_agent):

        return {
            "status": "task_assigned",
            "task": task,
            "assigned_to": target_agent,
            "success": True
        }

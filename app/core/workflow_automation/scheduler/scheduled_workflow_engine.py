class ScheduledWorkflowEngine:

    def schedule(self, workflow_name, run_time):

        return {
            "status": "workflow_scheduled",
            "workflow": workflow_name,
            "run_time": run_time,
            "enabled": True
        }

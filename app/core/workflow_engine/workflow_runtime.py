from app.core.workflow_engine.workflow_executor import workflow_executor


class WorkflowRuntime:

    async def run(self, workflow):

        execution = await workflow_executor.execute(workflow)

        response = {
            "status": execution.status,
            "completed": execution.completed,
            "failed": execution.failed,
            "results": execution.results,
            "steps": len(execution.results),
            "total_steps": len(execution.results),
        }

        if hasattr(execution, "workflow"):
            response["workflow"] = execution.workflow

        return response


workflow_runtime = WorkflowRuntime()

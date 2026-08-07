from app.core.workflow_automation.executor.workflow_executor import WorkflowExecutor

executor = WorkflowExecutor()

workflow = {
    "name": "Enterprise Morning Workflow",
    "actions": [
        "check_email",
        "analyze_pdf",
        "update_knowledge"
    ]
}

result = executor.execute(workflow)

print(result)

assert result["status"] == "workflow_executed"
assert result["total_steps"] == 3
assert result["success"] is True

print("PASS | Workflow Executor Engine")

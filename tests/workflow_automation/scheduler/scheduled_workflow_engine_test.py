from app.core.workflow_automation.scheduler.scheduled_workflow_engine import ScheduledWorkflowEngine

engine = ScheduledWorkflowEngine()

result = engine.schedule(
    "Enterprise Morning Workflow",
    "08:00"
)

print(result)

assert result["status"] == "workflow_scheduled"
assert result["enabled"] is True

print("PASS | Scheduled Workflow Engine")

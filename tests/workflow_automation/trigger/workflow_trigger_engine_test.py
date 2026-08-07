from app.core.workflow_automation.trigger.workflow_trigger_engine import WorkflowTriggerEngine

engine = WorkflowTriggerEngine()

result = engine.evaluate(
    "08:00",
    "08:00"
)

print(result)

assert result["status"] == "trigger_evaluated"
assert result["activated"] is True

print("PASS | Workflow Trigger Engine")

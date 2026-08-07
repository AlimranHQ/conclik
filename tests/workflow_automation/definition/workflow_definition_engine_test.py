from app.core.workflow_automation.definition.workflow_definition_engine import WorkflowDefinitionEngine

engine = WorkflowDefinitionEngine()

result = engine.create(
    "Enterprise Morning Workflow",
    "08:00",
    [
        "check_email",
        "analyze_pdf",
        "update_knowledge"
    ]
)

print(result)

assert result["status"] == "workflow_created"
assert result["workflow"]["steps"] == 3
assert result["workflow"]["enabled"] is True

print("PASS | Workflow Definition Engine")

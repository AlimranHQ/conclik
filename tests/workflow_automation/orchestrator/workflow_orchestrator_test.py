from app.core.workflow_automation.orchestrator.workflow_orchestrator import WorkflowOrchestrator

engine = WorkflowOrchestrator()

result = engine.run()

print(result)

assert result["status"] == "workflow_ready"
assert result["execution"]["success"] is True

print("PASS | Workflow Orchestrator")

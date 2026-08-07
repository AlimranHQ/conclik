from app.core.workflow_intelligence.registry.workflow_registry import WorkflowRegistry

registry = WorkflowRegistry()

registry.register(
    "EnterpriseReportWorkflow",
    "intelligent_workflow"
)

registry.register(
    "KnowledgeOptimizationWorkflow",
    "ai_workflow"
)

result = registry.list_workflows()

print(result)

assert result["status"] == "workflows_available"
assert result["count"] == 2

print("PASS | Workflow Registry Foundation")

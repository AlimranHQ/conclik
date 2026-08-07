from app.core.workflow_intelligence.planner.workflow_planner_engine import WorkflowPlannerEngine

planner = WorkflowPlannerEngine()

planner.create_plan(
    "EnterpriseReportWorkflow",
    [
        "Collect Data",
        "Analyze Report",
        "Generate Insight"
    ]
)

result = planner.list_plans()

print(result)

assert result["status"] == "workflow_plans_available"
assert result["count"] == 1
assert result["plans"][0]["planned"] is True

print("PASS | Workflow Planner Engine Foundation")

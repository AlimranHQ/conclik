from app.core.autonomous_intelligence.planning.action_planning_engine import ActionPlanningEngine

engine = ActionPlanningEngine()

engine.create_plan(
    "EnterpriseDecisionAutonomy",
    [
        "Analyze Context",
        "Select Action",
        "Execute Decision"
    ]
)

result = engine.list_plans()

print(result)

assert result["status"] == "action_plans_available"
assert result["plans"][0]["planned"] is True

print("PASS | Action Planning Engine Foundation")

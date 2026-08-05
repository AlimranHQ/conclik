from app.core.executive_ai.action_plan.enterprise_action_planner import EnterpriseActionPlanner


result = EnterpriseActionPlanner().create_plan()

print(result)

assert result["status"] == "action_plan_ready"

assert result["phases"] == 5

assert result["priority"] == "high"

print("PASS | Enterprise Action Planner")

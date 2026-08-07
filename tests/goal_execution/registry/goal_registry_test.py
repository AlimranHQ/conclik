from app.core.goal_execution.registry.goal_registry import GoalRegistry

registry = GoalRegistry()

registry.register(
    "EnterpriseAutonomousExecution",
    "agi_goal"
)

registry.register(
    "ContinuousSelfImprovement",
    "optimization_goal"
)

result = registry.list_goals()

print(result)

assert result["status"] == "goals_available"
assert result["count"] == 2

print("PASS | Goal Registry Foundation")

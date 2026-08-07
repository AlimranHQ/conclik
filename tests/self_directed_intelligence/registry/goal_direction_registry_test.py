from app.core.self_directed_intelligence.registry.goal_direction_registry import GoalDirectionRegistry

registry = GoalDirectionRegistry()

registry.register(
    "EnterpriseSelfDirectedIntelligence",
    "self_directed_goal"
)

registry.register(
    "ContinuousImprovementCapability",
    "self_improvement"
)

result = registry.list_goals()

print(result)

assert result["status"] == "goals_available"
assert result["count"] == 2

print("PASS | Goal Direction Registry Foundation")

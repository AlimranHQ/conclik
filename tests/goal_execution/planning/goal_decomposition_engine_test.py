from app.core.goal_execution.planning.goal_decomposition_engine import GoalDecompositionEngine

engine = GoalDecompositionEngine()

engine.decompose(
    "EnterpriseAutonomousExecution",
    [
        "Analyze Goal",
        "Create Strategy",
        "Generate Tasks",
        "Execute Tasks",
        "Evaluate Result"
    ]
)

result = engine.list_plans()

print(result)

assert result["status"] == "goal_plans_available"
assert result["plans"][0]["decomposed"] is True

print("PASS | Goal Decomposition Engine Foundation")

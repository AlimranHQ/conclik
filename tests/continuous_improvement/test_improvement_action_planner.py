import asyncio

from app.core.continuous_improvement.improvement_action_planner import (
    ImprovementActionPlanner,
)


async def run():

    planner = ImprovementActionPlanner()

    result = await planner.plan()

    print(result)

    plan = result["plan"]

    assert result["status"] == "improvement_action_planned"
    assert plan["target_area"] == "execution"
    assert plan["gap"] == 2.22
    assert plan["priority"] == "high"
    assert plan["primary_action"] == "strengthen_execution_pipeline"
    assert plan["action_count"] == 1
    assert plan["mode"] == "targeted_continuous_improvement"

    print("PASS | Improvement Action Planner")


if __name__ == "__main__":
    asyncio.run(run())

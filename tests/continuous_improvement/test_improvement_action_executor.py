import asyncio

from app.core.continuous_improvement.improvement_action_executor import (
    ImprovementActionExecutor,
)


async def run():

    executor = ImprovementActionExecutor()

    result = await executor.execute()

    print(result)

    execution = result["execution"]

    assert result["status"] == "improvement_action_executed"
    assert execution["target_area"] == "execution"
    assert execution["action"] == "strengthen_execution_pipeline"
    assert execution["priority"] == "high"
    assert execution["gap"] == 2.22
    assert execution["execution_mode"] == "immediate_improvement"
    assert execution["result"] == "improvement_action_applied"
    assert execution["success"] is True

    print("PASS | Improvement Action Executor")


if __name__ == "__main__":
    asyncio.run(run())

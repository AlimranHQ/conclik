import asyncio

from app.core.runtime_intelligence.feedback.feedback_loop import (
    feedback_loop,
)


print("=== Intelligence Feedback Loop Test ===")


async def main():

    result = await feedback_loop.run(
        {
            "status": "execution_completed",
            "goal": "Build Conclik AI Operating System",
        }
    )

    print(result)

    assert result["status"] == "feedback_completed"
    assert result["metrics"]["status"] == "metrics_recorded"
    assert result["intelligence"]["status"] == "intelligence_ready"
    assert result["decision"] == "continue"

    print("PASS | Intelligence Feedback Loop working")


asyncio.run(main())

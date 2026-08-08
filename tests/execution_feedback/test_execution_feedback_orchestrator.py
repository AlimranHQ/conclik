import asyncio

from app.core.execution_feedback.execution_feedback_orchestrator import (
    ExecutionFeedbackOrchestrator,
)


async def run():

    orchestrator = ExecutionFeedbackOrchestrator()

    result = await orchestrator.run(
        {
            "score": 93.78,
        },
        {
            "score": 96.0,
        },
        {
            "previous_score": 90.0,
        },
        [
            {
                "name": "strategy_beta",
                "score": 96,
            },
            {
                "name": "strategy_gamma",
                "score": 89,
            },
            {
                "name": "strategy_alpha",
                "score": 84,
            },
        ],
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_completed"
    )

    feedback = result["feedback"]["feedback"]
    learning = result["learning"]["learning"]
    optimization = result["optimization"]["optimization"]
    decision = result["decision"]["decision"]

    assert feedback["score"] == 94.89
    assert learning["score"] == 95.67
    assert optimization["score"] == 95.32
    assert decision["score"] == 95.30

    assert (
        decision["action"]
        == "reinforce_execution_strategy"
    )

    assert (
        decision["strategy"]["name"]
        == "strategy_beta"
    )

    assert (
        optimization["selected_strategy"]["optimized_score"]
        == 98.68
    )

    assert (
        feedback["score"] >= 90
        and learning["score"] >= 90
        and optimization["score"] >= 90
        and decision["score"] >= 90
    )

    print(
        "PASS | Enterprise Execution Feedback Orchestrator"
    )


asyncio.run(run())

import asyncio

from app.core.execution_feedback.execution_feedback_pattern_analyzer import (
    ExecutionFeedbackPatternAnalyzer,
)


async def run():

    analyzer = ExecutionFeedbackPatternAnalyzer()

    result = await analyzer.analyze(
        {
            "score": 94.89,
            "signal": "strong_positive",
            "recommendation": "reinforce_strategy",
        }
    )

    print(result)

    assert result["status"] == (
        "execution_feedback_patterns_analyzed"
    )

    analysis = result["analysis"]

    assert analysis["pattern_score"] == 94.89

    assert analysis["patterns"] == [
        "strong_positive_feedback_pattern",
        "strategy_reinforcement_pattern",
    ]

    assert analysis["pattern_count"] == 2

    assert analysis["priority"] == "low"

    assert analysis["recommendation"] == (
        "retain_positive_feedback_patterns"
    )

    print(
        "PASS | Execution Feedback Pattern Analyzer"
    )


asyncio.run(run())

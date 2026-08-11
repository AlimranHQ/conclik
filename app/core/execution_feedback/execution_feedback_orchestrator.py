from app.core.execution_feedback.execution_feedback_engine import (
    ExecutionFeedbackEngine,
)
from app.core.execution_feedback.execution_feedback_pattern_analyzer import (
    ExecutionFeedbackPatternAnalyzer,
)
from app.core.execution_feedback.execution_feedback_strategy_engine import (
    ExecutionFeedbackStrategyEngine,
)
from app.core.execution_feedback.execution_feedback_decision_engine import (
    ExecutionFeedbackDecisionEngine,
)


class ExecutionFeedbackOrchestrator:

    async def run(self, context):
        feedback_engine = ExecutionFeedbackEngine()
        pattern_analyzer = ExecutionFeedbackPatternAnalyzer()
        strategy_engine = ExecutionFeedbackStrategyEngine()
        decision_engine = ExecutionFeedbackDecisionEngine()

        feedback_input = context.get(
            "feedback",
            {},
        )

        feedback_result = await feedback_engine.analyze(
            feedback_input,
            context.get("outcome", {}),
        )

        feedback = feedback_result["feedback"]

        pattern_input = context.get(
            "patterns",
            {},
        )

        # এখানে দুটি আর্গুমেন্টকে একটি ডিকশনারি আকারে পাঠানো হয়েছে
        pattern_result = await pattern_analyzer.analyze({
            "feedback": feedback,
            "pattern_input": pattern_input,
        })

        patterns = pattern_result["analysis"]

        strategy_result = await strategy_engine.select(
            patterns
        )

        strategy = strategy_result["strategy"]

        selected_strategy = strategy[
            "selected_strategy"
        ]

        decision_context = {
            "feedback_score": feedback["score"],
            "pattern_score": patterns[
                "pattern_score"
            ],
            "strategy_score": selected_strategy[
                "feedback_score"
            ],
            "selected_strategy": selected_strategy[
                "name"
            ],
            "priority": strategy["priority"],
        }

        decision_result = await decision_engine.decide(
            decision_context
        )

        return {
            "status": "execution_feedback_completed",
            "feedback": feedback,
            "patterns": patterns,
            "strategy": strategy,
            "decision": decision_result[
                "decision"
            ],
        }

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
        context = context or {}

        feedback_input = context.get("feedback", {})
        outcome = context.get("outcome", {})

        feedback_engine = ExecutionFeedbackEngine()

        feedback = await feedback_engine.analyze(
            feedback_input,
            outcome,
        )

        pattern_analyzer = ExecutionFeedbackPatternAnalyzer()

        patterns = await pattern_analyzer.analyze(
            feedback["feedback"]
        )

        strategy_engine = ExecutionFeedbackStrategyEngine()

        strategy = await strategy_engine.select(
            patterns["analysis"]
        )

        strategy_data = strategy["strategy"]

        decision_context = {
            "feedback_score": feedback["feedback"].get("score", 0),
            "pattern_score": patterns["analysis"].get(
                "pattern_score", 0
            ),
            "strategy_score": strategy_data.get(
                "selected_strategy", {}
            ).get("feedback_score", 0),
            "selected_strategy": strategy_data.get(
                "selected_strategy", {}
            ).get("name", ""),
            "priority": patterns["analysis"].get(
                "priority", "high"
            ),
        }

        decision_engine = ExecutionFeedbackDecisionEngine()

        decision = await decision_engine.decide(
            decision_context
        )

        return {
            "status": "execution_feedback_completed",
            "feedback": feedback["feedback"],
            "patterns": patterns["analysis"],
            "strategy": strategy_data,
            "decision": decision["decision"],
        }

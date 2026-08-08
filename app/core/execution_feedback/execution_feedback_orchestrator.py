from app.core.execution_feedback.execution_feedback_engine import (
    ExecutionFeedbackEngine,
)
from app.core.execution_feedback.feedback_learning_engine import (
    FeedbackLearningEngine,
)
from app.core.execution_feedback.feedback_strategy_optimizer import (
    FeedbackStrategyOptimizer,
)
from app.core.execution_feedback.execution_feedback_decision_engine import (
    ExecutionFeedbackDecisionEngine,
)


class ExecutionFeedbackOrchestrator:

    async def run(
        self,
        execution,
        outcome,
        history,
        strategies,
    ):
        feedback_engine = ExecutionFeedbackEngine()
        learning_engine = FeedbackLearningEngine()
        strategy_optimizer = FeedbackStrategyOptimizer()
        decision_engine = ExecutionFeedbackDecisionEngine()

        feedback = await feedback_engine.analyze(
            execution,
            outcome,
        )

        learning = await learning_engine.learn(
            feedback["feedback"],
            history,
        )

        optimization = await strategy_optimizer.optimize(
            feedback["feedback"],
            learning["learning"],
            strategies,
        )

        decision = await decision_engine.decide(
            feedback["feedback"],
            learning["learning"],
            optimization["optimization"],
        )

        return {
            "status": "execution_feedback_completed",
            "feedback": feedback,
            "learning": learning,
            "optimization": optimization,
            "decision": decision,
        }

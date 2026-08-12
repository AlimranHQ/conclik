from app.core.execution_feedback.feedback_learning_engine import (
    FeedbackLearningEngine,
)
from app.core.execution_feedback.feedback_strategy_optimizer import (
    FeedbackStrategyOptimizer,
)
from app.core.adaptive_intelligence.adaptive_learning_feedback import (
    AdaptiveLearningFeedback,
)


class ExecutionFeedbackAdaptiveLearning:
    async def run(
        self,
        feedback,
        history=None,
        adaptation=None,
        strategy=None,
        strategies=None,
    ):
        feedback = feedback or {}
        history = history or {}
        adaptation = adaptation or {"score": 95}
        strategy = strategy or {"score": 95}

        if strategies is None:
            strategies = [
                {
                    "name": "feedback_strategy_alpha",
                    "score": 92,
                },
                {
                    "name": "feedback_strategy_beta",
                    "score": 95,
                },
                {
                    "name": "feedback_strategy_gamma",
                    "score": 90,
                },
            ]

        learning_engine = FeedbackLearningEngine()

        learning = await learning_engine.learn(
            feedback,
            history,
        )

        optimizer = FeedbackStrategyOptimizer()

        optimization = await optimizer.optimize(
            feedback,
            learning["learning"],
            strategies,
        )

        adaptive_feedback = AdaptiveLearningFeedback()

        adaptive = await adaptive_feedback.generate(
            learning["learning"],
            adaptation,
            strategy,
        )

        score = round(
            (
                learning["learning"].get("score", 0)
                + optimization["optimization"].get("score", 0)
                + adaptive["feedback"].get("score", 0)
            )
            / 3,
            2,
        )

        adaptive_result = {
            **adaptive,
            "score": adaptive["feedback"].get("score", 0),
        }

        return {
            "status": "execution_feedback_adaptive_learning_completed",
            "adaptive_learning": {
                "score": score,
                "learning": learning["learning"],
                "optimization": optimization["optimization"],
                "adaptive": adaptive_result,
            },
        }

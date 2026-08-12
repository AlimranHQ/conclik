from app.core.execution_feedback.execution_feedback_adaptive_learning import (
    ExecutionFeedbackAdaptiveLearning,
)
from app.core.adaptive_intelligence.adaptive_intelligence_orchestrator import (
    AdaptiveIntelligenceOrchestrator,
)


class ExecutionFeedbackAdaptiveIntelligence:

    async def run(
        self,
        feedback,
        reflection=None,
        meta_reasoning=None,
        strategies=None,
    ):
        reflection = reflection or {"score": 95}
        meta_reasoning = meta_reasoning or {"score": 95}

        adaptive_learning_engine = ExecutionFeedbackAdaptiveLearning()

        adaptive_learning_result = await adaptive_learning_engine.run(
            feedback,
        )

        adaptive_learning = adaptive_learning_result["adaptive_learning"]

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

        adaptive_orchestrator = AdaptiveIntelligenceOrchestrator()

        adaptive_result = await adaptive_orchestrator.run(
            {
                "learning": adaptive_learning["learning"],
                "reflection": reflection,
                "optimization": adaptive_learning["optimization"],
                "meta_reasoning": meta_reasoning,
                "strategies": strategies,
            }
        )

        adaptation_score = adaptive_result["adaptation"]["adaptation"].get(
            "score",
            0,
        )

        feedback_score = adaptive_result["feedback"]["feedback"].get(
            "score",
            0,
        )

        decision_score = adaptive_result["decision"]["decision"].get(
            "score",
            0,
        )

        integration_score = round(
            (
                adaptive_learning["score"]
                + adaptation_score
                + feedback_score
                + decision_score
            ) / 4,
            2,
        )

        if integration_score >= 90:
            signal = "strong_positive"
            recommendation = "reinforce_adaptive_strategy"
        elif integration_score >= 75:
            signal = "positive"
            recommendation = "continue_adaptation"
        elif integration_score >= 50:
            signal = "neutral"
            recommendation = "monitor_adaptation"
        else:
            signal = "negative"
            recommendation = "reassess_adaptive_strategy"

        return {
            "status": "execution_feedback_adaptive_intelligence_completed",
            "integration": {
                "score": integration_score,
                "signal": signal,
                "recommendation": recommendation,
                "adaptive_learning": adaptive_learning_result,
                "adaptive_intelligence": adaptive_result,
            },
        }

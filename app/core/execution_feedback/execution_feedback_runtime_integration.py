from app.core.execution_feedback.execution_feedback_adaptive_intelligence import (
    ExecutionFeedbackAdaptiveIntelligence,
)
from app.core.runtime_intelligence.coordinator.intelligence_coordinator import (
    IntelligenceCoordinator,
)


class ExecutionFeedbackRuntimeIntegration:

    async def run(
        self,
        feedback,
        runtime_result=None,
        reflection=None,
        meta_reasoning=None,
        strategies=None,
    ):
        runtime_result = runtime_result or {
            "status": "runtime_execution_completed",
            "success": True,
            "score": 100,
        }

        adaptive_engine = ExecutionFeedbackAdaptiveIntelligence()

        adaptive_result = await adaptive_engine.run(
            feedback,
            reflection=reflection,
            meta_reasoning=meta_reasoning,
            strategies=strategies,
        )

        integration = adaptive_result["integration"]

        coordinator = IntelligenceCoordinator()

        runtime_intelligence = await coordinator.run(
            runtime_result
        )

        runtime_intelligence["intelligence"] = runtime_intelligence.get(
            "feedback",
            {}
        ).get(
            "intelligence",
            {}
        )

        runtime_score = runtime_intelligence.get(
            "adaptive",
            {}
        ).get(
            "adaptive",
            {}
        ).get(
            "score",
            0,
        )

        if not runtime_score:
            runtime_score = runtime_result.get("score", 0)

        integration_score = round(
            (
                integration["score"]
                + runtime_score
            ) / 2,
            2,
        )

        if integration_score >= 90:
            signal = "strong_positive"
            recommendation = "reinforce_runtime_strategy"
        elif integration_score >= 75:
            signal = "positive"
            recommendation = "continue_runtime_adaptation"
        elif integration_score >= 50:
            signal = "neutral"
            recommendation = "monitor_runtime"
        else:
            signal = "negative"
            recommendation = "reassess_runtime_strategy"

        return {
            "status": "execution_feedback_runtime_integration_completed",
            "runtime_integration": {
                "score": integration_score,
                "signal": signal,
                "recommendation": recommendation,
                "adaptive_intelligence": adaptive_result,
                "runtime_intelligence": runtime_intelligence,
            },
        }

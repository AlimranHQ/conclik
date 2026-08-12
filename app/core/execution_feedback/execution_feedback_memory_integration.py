from app.core.persistent_learning_memory.persistent_learning_memory import (
    PersistentLearningMemory,
)
from app.core.enterprise_memory_bus.memory_bus import EnterpriseMemoryBus


class ExecutionFeedbackMemoryIntegration:

    def __init__(self):
        self.memory = PersistentLearningMemory()
        self.bus = EnterpriseMemoryBus()

    async def run(
        self,
        integration_result,
        goal="EnterpriseExecutionFeedback",
    ):
        integration_result = integration_result or {}

        runtime_integration = integration_result.get(
            "runtime_integration",
            {},
        )

        adaptive_intelligence = runtime_integration.get(
            "adaptive_intelligence",
            {},
        )

        adaptive = adaptive_intelligence.get(
            "integration",
            {},
        )

        adaptive_decision = (
            adaptive
            .get("adaptive_intelligence", {})
            .get("decision", {})
            .get("decision", {})
        )

        selected_strategy = (
            adaptive_decision.get("strategy", {})
            .get("name", "")
        )

        score = runtime_integration.get("score", 0)

        experience = {
            "goal": goal,
            "score": score,
            "strategy": selected_strategy,
            "recommendation": runtime_integration.get(
                "recommendation",
                "",
            ),
            "runtime_score": runtime_integration.get(
                "score",
                0,
            ),
            "integration_score": adaptive.get(
                "score",
                0,
            ),
        }

        stored = self.memory.remember(
            experience["goal"],
            experience["score"],
            experience["strategy"],
        )

        event = self.bus.publish(
            "ExecutionFeedbackMemoryIntegration",
            experience,
        )

        memory_score = min(100, round(
            (
                experience["score"]
                + experience["integration_score"]
            )
            / 2,
            2,
        ))
        if memory_score >= 90:
            signal = "strong_memory"
            recommendation = "reuse_successful_experience"
        elif memory_score >= 75:
            signal = "positive_memory"
            recommendation = "retain_experience"
        elif memory_score >= 50:
            signal = "neutral_memory"
            recommendation = "monitor_experience"
        else:
            signal = "weak_memory"
            recommendation = "reassess_experience"

        return {
            "status": "execution_feedback_memory_integration_completed",
            "memory_integration": {
                "score": memory_score,
                "signal": signal,
                "recommendation": recommendation,
                "experience": experience,
                "persistent_memory": stored,
                "memory_bus": event,
            },
        }

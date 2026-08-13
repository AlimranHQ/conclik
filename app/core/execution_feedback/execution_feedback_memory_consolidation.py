from app.core.execution_feedback.execution_feedback_memory_governance import ExecutionFeedbackMemoryGovernance

from app.core.memory.schema.memory_schema import MemoryRecord
from app.core.memory.memory_manager import memory_manager


class ExecutionFeedbackMemoryConsolidation:

    def __init__(self):
        self.governance = ExecutionFeedbackMemoryGovernance()

    def consolidate(self, memory_integration, memory_recall):
        memory_integration = memory_integration or {}
        memory_recall = memory_recall or {}

        experience = memory_integration.get("experience", {})
        recalled = memory_recall.get("experience") or {}

        governance_result = self.governance.govern(experience)
        if governance_result.get("memory_governance", {}).get("score", 0) < 90:
            return governance_result

        goal = experience.get(
            "goal",
            recalled.get("goal", "EnterpriseExecutionFeedback"),
        )

        record = MemoryRecord(
            goal=goal,
            workflow={
                "source": "execution_feedback",
                "status": "consolidated",
            },
            reflection={
                "signal": memory_integration.get("signal", ""),
                "recommendation": memory_integration.get(
                    "recommendation", ""
                ),
            },
            learning={
                "score": experience.get("score", 0),
                "strategy": experience.get("strategy", ""),
            },
            adaptive={
                "runtime_score": experience.get("runtime_score", 0),
                "integration_score": experience.get(
                    "integration_score", 0
                ),
                "recall_score": memory_recall.get("score", 0),
            },
            metadata={
                "consolidation_source": "Phase96",
                "memory_recall_count": memory_recall.get("count", 0),
                "recalled_strategy": recalled.get("strategy", ""),
            },
        )

        memory_manager.save(goal, record)

        scores = [
            experience.get("score", 0),
            experience.get("integration_score", 0),
            memory_recall.get("score", 0),
        ]

        consolidation_score = min(100, round(
            sum(scores) / len(scores),
            2,
        ))
        if consolidation_score >= 90:
            signal = "strong_consolidation"
            recommendation = "retain_and_reuse_experience"
        elif consolidation_score >= 75:
            signal = "positive_consolidation"
            recommendation = "retain_with_monitoring"
        elif consolidation_score >= 50:
            signal = "neutral_consolidation"
            recommendation = "review_before_reuse"
        else:
            signal = "weak_consolidation"
            recommendation = "reassess_experience"

        return {
            "status": "execution_feedback_memory_consolidation_completed",
            "memory_consolidation": {
                "score": consolidation_score,
                "signal": signal,
                "recommendation": recommendation,
                "record": record,
                "recalled_experience": recalled,
            },
        }

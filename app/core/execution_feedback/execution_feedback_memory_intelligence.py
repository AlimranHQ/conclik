from app.core.execution_feedback.execution_feedback_memory_integration import (
    ExecutionFeedbackMemoryIntegration,
)
from app.core.execution_feedback.execution_feedback_memory_consolidation import (
    ExecutionFeedbackMemoryConsolidation,
)
from app.core.execution_feedback.execution_feedback_memory_recall import (
    ExecutionFeedbackMemoryRecall,
)


class ExecutionFeedbackMemoryIntelligence:

    async def run(
        self,
        integration_result,
        goal="EnterpriseExecutionFeedback",
    ):
        memory_engine = ExecutionFeedbackMemoryIntegration()

        stored = await memory_engine.run(
            integration_result,
            goal=goal,
        )

        memory_data = stored["memory_integration"]

        recall_engine = ExecutionFeedbackMemoryRecall(
            memory=memory_engine.memory,
        )

        recalled = await recall_engine.run(goal)

        recall_data = recalled["memory_recall"]

        consolidation_engine = ExecutionFeedbackMemoryConsolidation()
        consolidated = consolidation_engine.consolidate(
            memory_data,
            recall_data,
        )
        consolidation_data = consolidated["memory_consolidation"]

        store_score = memory_data.get("score", 0)
        recall_score = recall_data.get("score", 0)

        intelligence_score = min(100, round(
            (store_score + recall_score) / 2,
            2,
        ))
        if intelligence_score >= 90:
            signal = "strong_memory_intelligence"
            recommendation = "reuse_successful_experience"
        elif intelligence_score >= 75:
            signal = "positive_memory_intelligence"
            recommendation = "reuse_with_monitoring"
        elif intelligence_score >= 50:
            signal = "neutral_memory_intelligence"
            recommendation = "evaluate_experience"
        else:
            signal = "weak_memory_intelligence"
            recommendation = "reassess_experience"

        return {
            "status": (
                "execution_feedback_memory_intelligence_completed"
            ),
            "memory_intelligence": {
                "score": intelligence_score,
                "signal": signal,
                "recommendation": recommendation,
                "memory_store": stored,
                "memory_recall": recalled,
                "memory_consolidation": consolidated,
                "consolidation_score": consolidation_data.get("score", 0),
            },
        }

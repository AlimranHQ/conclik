import asyncio

from app.core.execution_feedback.execution_feedback_adaptive_learning import (
    ExecutionFeedbackAdaptiveLearning,
)
from app.core.adaptive_intelligence.adaptive_intelligence_orchestrator import (
    AdaptiveIntelligenceOrchestrator,
)


async def main():
    adaptive_learning_engine = ExecutionFeedbackAdaptiveLearning()

    adaptive_learning_result = await adaptive_learning_engine.run({
        "score": 95,
        "signal": "strong_positive",
        "recommendation": "reinforce_strategy",
    })

    adaptive_learning = adaptive_learning_result["adaptive_learning"]

    assert adaptive_learning["score"] >= 90
    assert adaptive_learning["learning"]["score"] >= 90
    assert adaptive_learning["optimization"]["score"] >= 90
    assert adaptive_learning["adaptive"]["score"] >= 90

    orchestrator = AdaptiveIntelligenceOrchestrator()

    adaptive_result = await orchestrator.run({
        "learning": adaptive_learning["learning"],
        "reflection": {"score": 95},
        "optimization": adaptive_learning["optimization"],
        "meta_reasoning": {"score": 95},
        "strategies": [
            {"name": "feedback_strategy_alpha", "score": 92},
            {"name": "feedback_strategy_beta", "score": 95},
            {"name": "feedback_strategy_gamma", "score": 90},
        ],
    })

    print(adaptive_result)

    assert adaptive_result["status"] == "adaptive_intelligence_completed"
    assert adaptive_result["adaptation"]["adaptation"]["score"] >= 90
    assert adaptive_result["strategy"]["selected_strategy"]["evolved_score"] >= 90
    assert adaptive_result["feedback"]["feedback"]["score"] >= 90
    assert adaptive_result["decision"]["decision"]["score"] >= 90

    print("PASS | Phase 95 Execution Feedback → Adaptive Intelligence Integration | Benchmark 90+")


if __name__ == "__main__":
    asyncio.run(main())

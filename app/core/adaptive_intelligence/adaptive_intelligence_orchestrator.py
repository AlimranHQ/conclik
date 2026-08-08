from app.core.adaptive_intelligence.adaptive_intelligence_engine import (
    AdaptiveIntelligenceEngine,
)
from app.core.adaptive_intelligence.adaptive_strategy_evolution import (
    AdaptiveStrategyEvolution,
)
from app.core.adaptive_intelligence.adaptive_learning_feedback import (
    AdaptiveLearningFeedback,
)
from app.core.adaptive_intelligence.adaptive_decision_controller import (
    AdaptiveDecisionController,
)


class AdaptiveIntelligenceOrchestrator:

    def __init__(self):

        self.engine = AdaptiveIntelligenceEngine()
        self.strategy_evolution = AdaptiveStrategyEvolution()
        self.learning_feedback = AdaptiveLearningFeedback()
        self.decision_controller = AdaptiveDecisionController()

    async def run(self, context):

        learning = context.get("learning", {})
        reflection = context.get("reflection", {})
        optimization = context.get("optimization", {})
        meta_reasoning = context.get("meta_reasoning", {})
        strategies = context.get("strategies", [])

        adaptation_result = await self.engine.adapt(
            {
                "learning": learning,
                "reflection": reflection,
                "optimization": optimization,
                "meta_reasoning": meta_reasoning,
            }
        )

        adaptation = adaptation_result["adaptation"]

        strategy_result = await self.strategy_evolution.evolve(
            strategies,
            adaptation,
        )

        selected_strategy = strategy_result[
            "selected_strategy"
        ]

        feedback_result = await self.learning_feedback.generate(
            learning,
            adaptation,
            selected_strategy,
        )

        feedback = feedback_result["feedback"]

        decision_result = await self.decision_controller.decide(
            adaptation,
            selected_strategy,
            feedback,
        )

        return {
            "status": "adaptive_intelligence_completed",
            "adaptation": adaptation_result,
            "strategy": strategy_result,
            "feedback": feedback_result,
            "decision": decision_result,
        }

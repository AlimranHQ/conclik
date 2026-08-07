from app.core.meta_reasoning.meta_reasoning_engine import (
    MetaReasoningEngine,
)
from app.core.meta_reasoning.reasoning_quality_evaluator import (
    ReasoningQualityEvaluator,
)
from app.core.meta_reasoning.reasoning_strategy_selector import (
    ReasoningStrategySelector,
)
from app.core.meta_reasoning.meta_reasoning_decision_engine import (
    MetaReasoningDecisionEngine,
)


class MetaReasoningOrchestrator:

    def __init__(self):

        self.engine = MetaReasoningEngine()
        self.quality_evaluator = ReasoningQualityEvaluator()
        self.strategy_selector = ReasoningStrategySelector()
        self.decision_engine = MetaReasoningDecisionEngine()

    async def run(self, context):

        reasoning = context.get("reasoning", {})
        reflection = context.get("reflection", {})
        optimization = context.get("optimization", {})
        quality_context = context.get("quality", {})
        strategies = context.get("strategies", [])

        meta_result = await self.engine.analyze(
            {
                "reasoning": reasoning,
                "reflection": reflection,
                "optimization": optimization,
            }
        )

        quality_result = await self.quality_evaluator.evaluate(
            quality_context
        )

        strategy_result = await self.strategy_selector.select(
            strategies,
            quality_result["quality"],
        )

        decision_result = await self.decision_engine.decide(
            meta_result["meta_reasoning"],
            quality_result["quality"],
            strategy_result["selected_strategy"],
        )

        return {
            "status": "meta_reasoning_completed",
            "meta_reasoning": meta_result,
            "quality": quality_result,
            "strategy": strategy_result,
            "decision": decision_result,
        }

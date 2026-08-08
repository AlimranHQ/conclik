from app.core.adaptive_optimization.adaptive_optimization_engine import (
    AdaptiveOptimizationEngine,
)
from app.core.adaptive_optimization.optimization_gap_analyzer import (
    OptimizationGapAnalyzer,
)
from app.core.adaptive_optimization.adaptive_optimization_strategy_engine import (
    AdaptiveOptimizationStrategyEngine,
)
from app.core.adaptive_optimization.adaptive_optimization_decision_engine import (
    AdaptiveOptimizationDecisionEngine,
)


class AdaptiveOptimizationOrchestrator:

    async def run(self, context=None):

        context = context or {}

        optimization_engine = AdaptiveOptimizationEngine()
        gap_analyzer = OptimizationGapAnalyzer()
        strategy_engine = AdaptiveOptimizationStrategyEngine()
        decision_engine = AdaptiveOptimizationDecisionEngine()

        optimization = await optimization_engine.optimize(context)

        optimization_data = optimization["optimization"]

        gap = await gap_analyzer.analyze({
            "optimized_score": optimization_data["optimized_score"],
            "target_score": optimization_data["target_score"],
        })

        gap_data = gap["analysis"]

        strategy = await strategy_engine.select({
            "optimization_gap": gap_data["optimization_gap"],
            "priority": gap_data["priority"],
        })

        strategy_data = strategy["strategy"]["selected_strategy"]

        decision = await decision_engine.decide({
            "optimized_score": optimization_data["optimized_score"],
            "optimization_gap": gap_data["optimization_gap"],
            "priority": gap_data["priority"],
            "strategy": strategy_data,
        })

        return {
            "status": "adaptive_optimization_completed",
            "optimization": optimization,
            "gap": gap,
            "strategy": strategy,
            "decision": decision,
        }

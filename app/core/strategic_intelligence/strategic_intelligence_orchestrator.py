from app.core.strategic_intelligence.strategic_intelligence_engine import (
    StrategicIntelligenceEngine,
)
from app.core.strategic_intelligence.opportunity_analyzer import (
    OpportunityAnalyzer,
)
from app.core.strategic_intelligence.strategic_risk_evaluator import (
    StrategicRiskEvaluator,
)
from app.core.strategic_intelligence.long_term_strategy_optimizer import (
    LongTermStrategyOptimizer,
)
from app.core.strategic_intelligence.strategy_priority_engine import (
    StrategyPriorityEngine,
)


class StrategicIntelligenceOrchestrator:

    async def run(self, foresight, comparison):

        intelligence_engine = (
            StrategicIntelligenceEngine()
        )

        opportunity_analyzer = (
            OpportunityAnalyzer()
        )

        risk_evaluator = (
            StrategicRiskEvaluator()
        )

        optimizer = (
            LongTermStrategyOptimizer()
        )

        priority_engine = (
            StrategyPriorityEngine()
        )

        intelligence = (
            await intelligence_engine.analyze(
                foresight
            )
        )

        strategy = intelligence["strategy"]

        opportunity = (
            await opportunity_analyzer.analyze(
                strategy,
                foresight,
            )
        )

        opportunity_data = (
            opportunity["opportunity"]
        )

        risk = (
            await risk_evaluator.evaluate(
                strategy,
                comparison,
            )
        )

        risk_data = risk["risk"]

        optimization = (
            await optimizer.optimize(
                strategy,
                opportunity_data,
                risk_data,
                foresight,
            )
        )

        optimization_data = (
            optimization["optimization"]
        )

        priority = (
            await priority_engine.prioritize(
                optimization_data,
                opportunity_data,
                risk_data,
            )
        )

        return {
            "status": (
                "strategic_intelligence_completed"
            ),
            "intelligence": intelligence,
            "opportunity": opportunity,
            "risk": risk,
            "optimization": optimization,
            "priority": priority,
        }

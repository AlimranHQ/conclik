from app.core.foresight_intelligence.foresight_engine import (
    ForesightEngine,
)
from app.core.foresight_intelligence.scenario_generation_engine import (
    ScenarioGenerationEngine,
)
from app.core.foresight_intelligence.scenario_risk_comparator import (
    ScenarioRiskComparator,
)
from app.core.foresight_intelligence.foresight_strategy_selector import (
    ForesightStrategySelector,
)


class ForesightOrchestrator:

    def __init__(self):

        self.foresight_engine = ForesightEngine()
        self.scenario_generator = ScenarioGenerationEngine()
        self.risk_comparator = ScenarioRiskComparator()
        self.strategy_selector = ForesightStrategySelector()

    async def run(self, context):

        prediction = context.get(
            "prediction",
            {},
        )

        foresight_result = await self.foresight_engine.analyze(
            prediction
        )

        scenario_result = await self.scenario_generator.generate(
            prediction
        )

        scenarios = scenario_result["scenarios"]

        comparison_result = await self.risk_comparator.compare(
            scenarios
        )

        comparison = comparison_result["comparison"]

        strategy_result = await self.strategy_selector.select(
            context.get("strategies", []),
            comparison,
        )

        return {
            "status": "foresight_completed",
            "foresight": foresight_result,
            "scenarios": scenario_result,
            "comparison": comparison_result,
            "strategy": strategy_result,
        }

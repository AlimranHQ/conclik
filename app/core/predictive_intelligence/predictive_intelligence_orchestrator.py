from app.core.predictive_intelligence.predictive_intelligence_engine import (
    PredictiveIntelligenceEngine,
)
from app.core.predictive_intelligence.outcome_probability_analyzer import (
    OutcomeProbabilityAnalyzer,
)
from app.core.predictive_intelligence.predictive_risk_forecaster import (
    PredictiveRiskForecaster,
)
from app.core.predictive_intelligence.predictive_strategy_selector import (
    PredictiveStrategySelector,
)


class PredictiveIntelligenceOrchestrator:

    def __init__(self):

        self.engine = PredictiveIntelligenceEngine()
        self.probability_analyzer = OutcomeProbabilityAnalyzer()
        self.risk_forecaster = PredictiveRiskForecaster()
        self.strategy_selector = PredictiveStrategySelector()

    async def run(self, context):

        prediction_result = await self.engine.predict(
            {
                "adaptive_score": context.get(
                    "adaptive_score",
                    0,
                ),
                "meta_reasoning_score": context.get(
                    "meta_reasoning_score",
                    0,
                ),
                "optimization_score": context.get(
                    "optimization_score",
                    0,
                ),
                "reflection_score": context.get(
                    "reflection_score",
                    0,
                ),
            }
        )

        prediction = prediction_result["prediction"]

        probability_result = await self.probability_analyzer.analyze(
            prediction
        )

        probability = probability_result["probability"]

        risk_result = await self.risk_forecaster.forecast(
            probability
        )

        risk = risk_result["risk_forecast"]

        strategy_result = await self.strategy_selector.select(
            context.get("strategies", []),
            prediction,
            risk,
        )

        return {
            "status": "predictive_intelligence_completed",
            "prediction": prediction_result,
            "probability": probability_result,
            "risk": risk_result,
            "strategy": strategy_result,
        }

import asyncio

from app.core.predictive_intelligence.predictive_intelligence_orchestrator import (
    PredictiveIntelligenceOrchestrator,
)


async def run():

    orchestrator = PredictiveIntelligenceOrchestrator()

    result = await orchestrator.run(
        {
            "adaptive_score": 95,
            "meta_reasoning_score": 95,
            "optimization_score": 96,
            "reflection_score": 96,
            "strategies": [
                {
                    "name": "strategy_alpha",
                    "score": 84,
                },
                {
                    "name": "strategy_beta",
                    "score": 96,
                },
                {
                    "name": "strategy_gamma",
                    "score": 89,
                },
            ],
        }
    )

    print(result)

    assert result["status"] == (
        "predictive_intelligence_completed"
    )

    assert result["prediction"]["status"] == (
        "prediction_completed"
    )

    assert result["prediction"]["prediction"]["score"] == (
        95.45
    )

    assert result["probability"]["status"] == (
        "probability_analyzed"
    )

    assert result["probability"]["probability"]["success"] == (
        0.955
    )

    assert result["probability"]["probability"]["risk"] == (
        0.018
    )

    assert result["risk"]["status"] == (
        "risk_forecast_completed"
    )

    assert result["risk"]["risk_forecast"]["risk_score"] == (
        1.8
    )

    assert result["risk"]["risk_forecast"]["risk_level"] == (
        "low"
    )

    assert result["strategy"]["status"] == (
        "predictive_strategy_selected"
    )

    assert result["strategy"]["selected_strategy"]["name"] == (
        "strategy_beta"
    )

    assert result["strategy"]["selected_strategy"]["adjusted_score"] == (
        100.68
    )

    print(
        "PASS | Enterprise Predictive Intelligence Orchestrator"
    )


asyncio.run(run())

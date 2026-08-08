import asyncio

from app.core.predictive_intelligence.predictive_risk_forecaster import (
    PredictiveRiskForecaster,
)


async def run():

    forecaster = PredictiveRiskForecaster()

    result = await forecaster.forecast(
        {
            "success": 0.955,
            "neutral": 0.027,
            "risk": 0.018,
            "total": 1.0,
            "dominant_outcome": "success",
        }
    )

    print(result)

    assert result["status"] == (
        "risk_forecast_completed"
    )

    risk = result["risk_forecast"]

    assert risk["risk_score"] == 1.8
    assert risk["risk_level"] == "low"
    assert risk["warning"] == (
        "stable_condition"
    )

    assert risk["recommendation"] == (
        "continue_current_strategy"
    )

    assert risk["success_probability"] == 0.955
    assert risk["risk_probability"] == 0.018

    print(
        "PASS | Predictive Risk Forecaster"
    )


asyncio.run(run())

class PredictiveRiskForecaster:

    async def forecast(self, probability):

        risk_probability = probability.get(
            "risk",
            0,
        )

        success_probability = probability.get(
            "success",
            0,
        )

        risk_score = round(
            risk_probability * 100,
            2,
        )

        if risk_score >= 50:
            risk_level = "critical"
            warning = "immediate_risk"
            recommendation = "reassess_strategy"

        elif risk_score >= 25:
            risk_level = "high"
            warning = "elevated_risk"
            recommendation = "increase_monitoring"

        elif risk_score >= 10:
            risk_level = "moderate"
            warning = "watch_condition"
            recommendation = "monitor_and_adjust"

        else:
            risk_level = "low"
            warning = "stable_condition"
            recommendation = "continue_current_strategy"

        return {
            "status": "risk_forecast_completed",
            "risk_forecast": {
                "risk_score": risk_score,
                "risk_level": risk_level,
                "warning": warning,
                "recommendation": recommendation,
                "success_probability": success_probability,
                "risk_probability": risk_probability,
            },
        }

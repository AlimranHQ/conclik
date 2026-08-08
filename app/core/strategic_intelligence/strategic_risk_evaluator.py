class StrategicRiskEvaluator:

    async def evaluate(self, strategy, comparison):

        strategy_score = strategy.get(
            "score",
            0,
        )

        risk_gap = comparison.get(
            "risk_gap",
            0,
        )

        risk_score = round(
            max(
                0,
                (100 - strategy_score) * 0.60
                + risk_gap * 0.40,
            ),
            2,
        )

        if risk_score >= 50:
            risk_level = "critical"
            mitigation = "reassess_strategy"

        elif risk_score >= 25:
            risk_level = "high"
            mitigation = "increase_controls"

        elif risk_score >= 10:
            risk_level = "moderate"
            mitigation = "strengthen_monitoring"

        else:
            risk_level = "low"
            mitigation = "maintain_current_controls"

        return {
            "status": "strategic_risk_evaluated",
            "risk": {
                "score": risk_score,
                "level": risk_level,
                "mitigation": mitigation,
                "strategy_score": strategy_score,
                "risk_gap": risk_gap,
            },
        }

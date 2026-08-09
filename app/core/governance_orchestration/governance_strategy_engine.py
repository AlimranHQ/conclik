class GovernanceStrategyEngine:

    def __init__(self):
        self.status = "initialized"

    async def evaluate(self, adaptive_result=None):
        adaptive_result = adaptive_result or {}

        adaptive = adaptive_result.get(
            "adaptive_governance",
            adaptive_result.get("runtime", adaptive_result)
        )

        score = adaptive.get("score", 0)
        confidence = adaptive.get("confidence", 0)
        risk = adaptive.get("risk", "high")
        control_level = adaptive.get("control_level", "strict")
        execution_ready = adaptive.get("execution_ready", False)

        if not isinstance(score, (int, float)):
            score = 0

        if not isinstance(confidence, (int, float)):
            confidence = 0

        score = float(score)
        confidence = float(confidence)

        strategies = [
            {
                "name": "light_monitoring",
                "base_score": 90.0,
                "risk_fit": 98.0 if risk == "low" else 75.0,
                "confidence_fit": confidence,
            },
            {
                "name": "controlled_execution",
                "base_score": 92.0,
                "risk_fit": 92.0 if risk in ("low", "moderate") else 80.0,
                "confidence_fit": confidence,
            },
            {
                "name": "strict_reassessment",
                "base_score": 88.0,
                "risk_fit": 98.0 if risk == "high" else 70.0,
                "confidence_fit": confidence,
            },
        ]

        evaluated = []

        for strategy in strategies:
            strategy_score = round(
                (
                    score * 0.40
                    + strategy["base_score"] * 0.20
                    + strategy["risk_fit"] * 0.20
                    + strategy["confidence_fit"] * 0.20
                ),
                2,
            )

            evaluated.append(
                {
                    "name": strategy["name"],
                    "score": strategy_score,
                }
            )

        selected = max(
            evaluated,
            key=lambda item: item["score"]
        )

        if not execution_ready:
            selected_name = "strict_reassessment"
        else:
            selected_name = selected["name"]

        selected_score = next(
            item["score"]
            for item in evaluated
            if item["name"] == selected_name
        )

        self.status = "governance_strategy_evaluated"

        return {
            "status": self.status,
            "strategy": {
                "score": selected_score,
                "selected": selected_name,
                "control_level": control_level,
                "risk": risk,
                "confidence": confidence,
                "execution_ready": execution_ready,
                "strategies_evaluated": evaluated,
                "strategy_ready": (
                    selected_score >= 90
                    and execution_ready
                ),
            },
        }

class WorkforceCapacityAnalyzer:

    async def analyze(self, context=None):
        context = context or {}

        readiness_score = float(context.get("readiness_score", 95.59))
        target_capacity = int(context.get("target_capacity", 500))

        capacity_foundation = round(
            (
                readiness_score * 0.40
                + 95.0 * 0.20
                + 94.89 * 0.15
                + 98.22 * 0.15
                + 95.45 * 0.10
            ),
            2,
        )

        if capacity_foundation >= 90:
            status = "high"
            recommendation = "scale_autonomous_workforce"
        elif capacity_foundation >= 80:
            status = "moderate"
            recommendation = "strengthen_scaling_foundation"
        else:
            status = "low"
            recommendation = "improve_workforce_capacity"

        return {
            "status": "workforce_capacity_analyzed",
            "capacity": {
                "target_capacity": target_capacity,
                "capacity_foundation_score": capacity_foundation,
                "readiness_score": readiness_score,
                "status": status,
                "recommendation": recommendation,
            },
        }

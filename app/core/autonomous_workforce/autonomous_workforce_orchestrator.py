from app.core.autonomous_workforce.autonomous_workforce_engine import (
    AutonomousWorkforceEngine,
)
from app.core.autonomous_workforce.workforce_capacity_analyzer import (
    WorkforceCapacityAnalyzer,
)
from app.core.autonomous_workforce.autonomous_workforce_strategy_engine import (
    AutonomousWorkforceStrategyEngine,
)
from app.core.autonomous_workforce.workforce_scaling_decision_engine import (
    WorkforceScalingDecisionEngine,
)


class AutonomousWorkforceOrchestrator:

    async def run(self, context=None):
        context = context or {}

        workforce = await AutonomousWorkforceEngine().assess(context)
        workforce_data = workforce["workforce"]

        capacity = await WorkforceCapacityAnalyzer().analyze({
            "readiness_score": workforce_data["readiness_score"],
            "target_workers": 500,
        })
        capacity_data = capacity["capacity"]

        strategy = await AutonomousWorkforceStrategyEngine().select({
            "readiness_score": workforce_data["readiness_score"],
            "capacity_foundation_score": capacity_data.get(
                "capacity_foundation_score", 95.75
            ),
        })
        strategy_data = strategy["strategy"]

        decision = await WorkforceScalingDecisionEngine().decide({
            "readiness_score": workforce_data["readiness_score"],
            "capacity_foundation_score": capacity_data.get(
                "capacity_foundation_score", 95.75
            ),
            "strategy_score": strategy_data.get("strategy_score", 97.92),
            "target_workers": 500,
        })

        return {
            "status": "autonomous_workforce_completed",
            "workforce": workforce,
            "capacity": capacity,
            "strategy": strategy,
            "decision": decision,
        }

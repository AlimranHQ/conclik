from app.core.risk_adaptive_governance.risk_adaptive_governance_runtime import (
    RiskAdaptiveGovernanceRuntime,
)
from app.core.governance_orchestration.governance_strategy_engine import (
    GovernanceStrategyEngine,
)


class GovernanceOrchestrationRuntime:

    def __init__(self):
        self.adaptive_runtime = RiskAdaptiveGovernanceRuntime()
        self.strategy_engine = GovernanceStrategyEngine()

    async def run(self, context=None):
        adaptive_result = await self.adaptive_runtime.run(context)

        strategy_result = await self.strategy_engine.evaluate(
            adaptive_result["runtime"]
        )

        strategy = strategy_result["strategy"]

        if strategy["strategy_ready"]:
            state = "governance_strategy_ready"
            next_action = strategy["selected"]
        else:
            state = "governance_strategy_reassessment_required"
            next_action = "strict_reassessment"

        return {
            "status": "governance_orchestration_runtime_ready",
            "runtime": {
                "score": strategy["score"],
                "selected_strategy": strategy["selected"],
                "control_level": strategy["control_level"],
                "risk": strategy["risk"],
                "confidence": strategy["confidence"],
                "state": state,
                "next_action": next_action,
                "strategy_ready": strategy["strategy_ready"],
                "strategies_evaluated": strategy["strategies_evaluated"],
                "adaptive_governance": adaptive_result,
            },
        }

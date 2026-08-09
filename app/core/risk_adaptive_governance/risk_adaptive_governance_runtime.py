from app.core.workforce_governance.workforce_governance_runtime import (
    WorkforceGovernanceRuntime,
)
from app.core.risk_adaptive_governance.risk_adaptive_governance_engine import (
    RiskAdaptiveGovernanceEngine,
)


class RiskAdaptiveGovernanceRuntime:

    def __init__(self):
        self.governance_runtime = WorkforceGovernanceRuntime()
        self.adaptive_engine = RiskAdaptiveGovernanceEngine()

    async def run(self, context=None):
        governance_result = await self.governance_runtime.run(context)

        adaptive_result = await self.adaptive_engine.evaluate(
            governance_result["runtime"]
        )

        adaptive = adaptive_result["adaptive_governance"]

        if adaptive["execution_ready"]:
            state = "adaptive_execution_ready"
            next_action = adaptive["adaptive_action"]
        else:
            state = "adaptive_reassessment_required"
            next_action = "hold_for_reassessment"

        return {
            "status": "risk_adaptive_governance_runtime_ready",
            "runtime": {
                "score": adaptive["score"],
                "governance_score": adaptive["governance_score"],
                "confidence": adaptive["confidence"],
                "risk": adaptive["risk"],
                "control_level": adaptive["control_level"],
                "adaptive_action": adaptive["adaptive_action"],
                "state": state,
                "next_action": next_action,
                "execution_ready": adaptive["execution_ready"],
                "governance": governance_result,
            },
        }

from app.core.workforce_evolution.workforce_evolution_runtime import (
    WorkforceEvolutionRuntime,
)
from app.core.workforce_governance.workforce_governance_engine import (
    WorkforceGovernanceEngine,
)


class WorkforceGovernanceRuntime:

    def __init__(self):
        self.evolution_runtime = WorkforceEvolutionRuntime()
        self.governance_engine = WorkforceGovernanceEngine()

    async def run(self, context=None):
        evolution_result = await self.evolution_runtime.run(context)

        orchestration = evolution_result["runtime"]["orchestration"]

        governance_result = await self.governance_engine.evaluate(
            orchestration
        )

        governance = governance_result["governance"]

        if governance["approved"]:
            state = "governance_approved"
            next_action = "authorize_workforce_evolution"
        else:
            state = "governance_rejected"
            next_action = "rework_workforce_evolution"

        return {
            "status": "workforce_governance_runtime_ready",
            "runtime": {
                "score": governance["score"],
                "evolution_score": governance["evolution_score"],
                "confidence": governance["confidence"],
                "risk": governance["risk"],
                "decision": governance["decision"],
                "state": state,
                "next_action": next_action,
                "approved": governance["approved"],
                "evolution": evolution_result,
            },
        }

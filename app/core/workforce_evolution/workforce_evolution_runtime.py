from app.core.workforce_evolution.workforce_evolution_orchestrator import (
    WorkforceEvolutionOrchestrator,
)


class WorkforceEvolutionRuntime:

    def __init__(self):
        self.orchestrator = WorkforceEvolutionOrchestrator()

    async def run(self, context=None):
        result = await self.orchestrator.orchestrate(context)

        orchestration = result["orchestration"]
        score = orchestration["score"]

        if score >= 90:
            state = "evolution_ready"
            next_action = "advance_workforce_capability"
        else:
            state = "improvement_required"
            next_action = "rework_workforce_capability"

        return {
            "status": "workforce_evolution_runtime_ready",
            "runtime": {
                "score": score,
                "state": state,
                "next_action": next_action,
                "evolution_ready": score >= 90,
                "orchestration": orchestration,
            },
        }

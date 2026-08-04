"""
Conclik Master Runtime Integration V1
"""

from app.core.runtime_intelligence.coordinator.intelligence_coordinator import (
    intelligence_coordinator,
)

from app.core.autonomous_decision.coordinator.decision_coordinator import (
    decision_coordinator,
)

from app.core.autonomous_action.coordinator.action_coordinator import (
    action_coordinator,
)


class RuntimeIntegration:

    async def run(self, runtime_data):

        intelligence = await intelligence_coordinator.run(
            runtime_data
        )

        decision = await decision_coordinator.run(
            runtime_data
        )

        action = await action_coordinator.run(
            decision["action"]
        )

        return {
            "status": "runtime_integrated",
            "intelligence": intelligence,
            "decision": decision,
            "action": action,
        }


runtime_integration = RuntimeIntegration()

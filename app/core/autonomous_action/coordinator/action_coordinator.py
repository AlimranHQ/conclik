"""
Conclik Autonomous Action Coordinator V1
"""

from app.core.autonomous_action.action_dispatcher import (
    action_dispatcher,
)

from app.core.autonomous_action.executor.action_executor import (
    action_executor,
)

from app.core.autonomous_action.router.command_router import (
    command_router,
)

from app.core.autonomous_action.recovery.recovery_executor import (
    recovery_executor,
)


class ActionCoordinator:

    async def run(self, action):

        dispatched = await action_dispatcher.run(
            action
        )

        executed = await action_executor.run(
            dispatched
        )

        routed = await command_router.run(
            executed
        )

        recovery = await recovery_executor.run(
            routed
        )

        return {
            "status": "action_completed",
            "dispatch": dispatched,
            "execution": executed,
            "routing": routed,
            "recovery": recovery,
        }


action_coordinator = ActionCoordinator()

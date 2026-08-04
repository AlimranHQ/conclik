"""
Conclik Autonomous Action Dispatcher V1
"""


class ActionDispatcher:

    async def dispatch(self, action):

        action_name = "unknown"

        if isinstance(action, dict):
            action_name = action.get(
                "action",
                "unknown"
            )

        return {
            "status": "action_dispatched",
            "action": action_name,
        }


    async def run(self, action):

        return await self.dispatch(
            action
        )


action_dispatcher = ActionDispatcher()

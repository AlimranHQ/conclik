"""
Conclik Autonomous Action Executor V1
"""


class ActionExecutor:

    async def execute(self, dispatched_action):

        action = "unknown"

        if isinstance(dispatched_action, dict):
            action = dispatched_action.get(
                "action",
                "unknown"
            )

        return {
            "status": "action_executed",
            "action": action,
            "result": "success",
        }


    async def run(self, dispatched_action):

        return await self.execute(
            dispatched_action
        )


action_executor = ActionExecutor()

"""
Conclik Autonomous Command Router V1
"""


class CommandRouter:

    async def route(self, executed_action):

        action = "unknown"

        if isinstance(executed_action, dict):
            action = executed_action.get(
                "action",
                "unknown"
            )

        return {
            "status": "command_routed",
            "action": action,
            "destination": "runtime",
        }


    async def run(self, executed_action):

        return await self.route(
            executed_action
        )


command_router = CommandRouter()

"""
Conclik Autonomous Action Resolver V1
"""


class ActionResolver:

    async def resolve(self, strategy):

        action = "monitor"

        if isinstance(strategy, dict):

            selected = strategy.get(
                "strategy",
                "keep_strategy"
            )

            if selected == "improve_strategy":

                action = "optimize_runtime"

            elif selected == "recovery_strategy":

                action = "execute_recovery"

            else:

                action = "continue_monitoring"


        return {
            "status": "action_resolved",
            "action": action,
        }


    async def run(self, strategy):

        return await self.resolve(
            strategy
        )


action_resolver = ActionResolver()

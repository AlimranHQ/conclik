"""
Conclik Autonomous Strategy Selector V1
"""


class StrategySelector:

    async def select(self, decision):

        strategy = "maintain"

        if isinstance(decision, dict):

            action = decision.get(
                "decision",
                "continue"
            )

            if action == "optimize":

                strategy = "improve_strategy"

            elif action == "recover":

                strategy = "recovery_strategy"

            else:

                strategy = "keep_strategy"


        return {
            "status": "strategy_selected",
            "strategy": strategy,
        }


    async def run(self, decision):

        return await self.select(
            decision
        )


strategy_selector = StrategySelector()

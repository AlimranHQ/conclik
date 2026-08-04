"""
Conclik Runtime Intelligence Adaptive Connector V1
"""

from app.core.brain.adaptive.adaptive_engine import (
    adaptive_engine,
)


class AdaptiveConnector:

    async def optimize(self, feedback):

        decision = feedback.get(
            "decision",
            "continue",
        )

        learning = {
            "action": (
                "improve_strategy"
                if decision == "optimize"
                else "keep_strategy"
            )
        }

        adaptive = await adaptive_engine.run(
            learning
        )

        return {
            "status": "adaptive_connected",
            "decision": decision,
            "adaptive": adaptive,
        }


    async def run(self, feedback):

        return await self.optimize(
            feedback
        )


adaptive_connector = AdaptiveConnector()

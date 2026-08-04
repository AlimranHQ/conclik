"""
Conclik Brain Bridge V1
"""

from app.core.brain.runtime.brain_runtime import brain_runtime


class BrainBridge:

    async def execute(self, goal):

        result = await brain_runtime.run(
            goal
        )

        return {
            "status": "brain_connected",
            "goal": goal,
            "brain": result,
        }


brain_bridge = BrainBridge()

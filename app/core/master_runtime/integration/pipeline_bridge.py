"""
Conclik Pipeline Bridge V2
"""

from app.core.pipeline_runtime.pipeline_runtime import pipeline_runtime


class PipelineBridge:

    async def execute(self, goal):

        result = await pipeline_runtime.run(goal)

        if isinstance(result, list):
            pipeline_result = {
                "status": "pipeline_completed",
                "steps": len(result),
                "results": result,
            }
        else:
            pipeline_result = result

        return {
            "status": "pipeline_connected",
            "goal": goal,
            "pipeline": pipeline_result,
        }


pipeline_bridge = PipelineBridge()

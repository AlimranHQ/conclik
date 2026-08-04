"""
Conclik Runtime Intelligence Feedback Loop V1
"""

from app.core.runtime_intelligence.metrics.metrics_collector import (
    metrics_collector,
)

from app.core.runtime_intelligence.intelligence_engine import (
    intelligence_engine,
)


class FeedbackLoop:

    async def process(self, runtime_result):

        metrics = await metrics_collector.record(
            runtime_result
        )

        intelligence = await intelligence_engine.run(
            runtime_result
        )

        decision = (
            "optimize"
            if intelligence["optimization_required"]
            else "continue"
        )

        return {
            "status": "feedback_completed",
            "metrics": metrics,
            "intelligence": intelligence,
            "decision": decision,
        }


    async def run(self, runtime_result):

        return await self.process(
            runtime_result
        )


feedback_loop = FeedbackLoop()

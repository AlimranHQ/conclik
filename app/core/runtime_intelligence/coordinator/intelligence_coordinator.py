"""
Conclik Runtime Intelligence Unified Coordinator V1
"""

from app.core.runtime_intelligence.feedback.feedback_loop import (
    feedback_loop,
)

from app.core.runtime_intelligence.adaptive.adaptive_connector import (
    adaptive_connector,
)


class IntelligenceCoordinator:

    async def run(self, runtime_result):

        feedback = await feedback_loop.run(
            runtime_result
        )

        adaptive = await adaptive_connector.run(
            feedback
        )

        return {
            "status": "intelligence_completed",
            "feedback": feedback,
            "adaptive": adaptive,
        }


intelligence_coordinator = IntelligenceCoordinator()

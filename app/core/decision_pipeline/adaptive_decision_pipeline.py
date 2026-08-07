from app.core.decision_pipeline.feedback_decision_pipeline import FeedbackDecisionPipeline
from app.core.adaptive_replanning.adaptive_replanning_engine import AdaptiveReplanningEngine


class AdaptiveDecisionPipeline:

    def __init__(self):
        self.pipeline = FeedbackDecisionPipeline()
        self.replanner = AdaptiveReplanningEngine()


    def run(self):

        result = self.pipeline.run()

        last_score = result["feedback"]["history"][-1]["score"]

        replan = self.replanner.replan(
            "EnterpriseAGIDecision",
            last_score
        )

        return {
            "status": "adaptive_decision_pipeline_ready",
            "pipeline": result,
            "replanning": replan
        }

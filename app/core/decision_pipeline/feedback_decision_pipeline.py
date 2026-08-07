from app.core.decision_pipeline.validated_decision_pipeline import ValidatedDecisionPipeline
from app.core.execution_feedback.execution_feedback_engine import ExecutionFeedbackEngine


class FeedbackDecisionPipeline:

    def __init__(self):
        self.pipeline = ValidatedDecisionPipeline()
        self.feedback = ExecutionFeedbackEngine()


    def run(self):

        result = self.pipeline.run()

        for execution in result["pipeline"]["executions"]:

            self.feedback.record_feedback(
                execution["goal"],
                execution["task"],
                execution["status"]
            )

        history = self.feedback.get_feedback_history()

        return {
            "status": "feedback_decision_pipeline_ready",
            "pipeline": result,
            "feedback": history
        }

from app.core.decision_pipeline.enterprise_decision_pipeline import EnterpriseDecisionPipeline
from app.core.decision_validation.validator.decision_validation_engine import DecisionValidationEngine


class ValidatedDecisionPipeline:

    def __init__(self):
        self.pipeline = EnterpriseDecisionPipeline()
        self.validator = DecisionValidationEngine()


    def run(self):

        pipeline = self.pipeline.run()

        validation = self.validator.validate(
            "EnterpriseAGIDecision",
            [
                "Goal Consistency",
                "Safety Check",
                "Performance Check",
                "Execution Readiness"
            ]
        )

        return {
            "status": "validated_decision_pipeline_ready",
            "pipeline": pipeline,
            "validation": validation
        }

from app.core.decision_intelligence.registry.decision_registry import DecisionRegistry
from app.core.decision_intelligence.evaluation.decision_evaluation_engine import DecisionEvaluationEngine
from app.core.decision_intelligence.monitoring.decision_outcome_monitor import DecisionOutcomeMonitor


class DecisionIntelligenceOrchestrator:

    def __init__(self):

        self.registry = DecisionRegistry()
        self.evaluation = DecisionEvaluationEngine()
        self.monitor = DecisionOutcomeMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseReportDecision",
            "ai_decision"
        )

        evaluation = self.evaluation.evaluate(
            "EnterpriseReportDecision",
            [
                "Accuracy",
                "Performance",
                "Business Impact"
            ]
        )

        outcome = self.monitor.record(
            "EnterpriseReportDecision",
            "approved"
        )

        return {
            "status": "decision_intelligence_ready",
            "registry": registered,
            "evaluation": evaluation,
            "outcome": outcome
        }

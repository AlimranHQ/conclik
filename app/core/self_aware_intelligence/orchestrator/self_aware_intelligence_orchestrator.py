from app.core.self_aware_intelligence.registry.self_awareness_registry import SelfAwarenessRegistry
from app.core.self_aware_intelligence.assessment.capability_assessment_engine import CapabilityAssessmentEngine
from app.core.self_aware_intelligence.monitoring.self_state_monitor import SelfStateMonitor


class SelfAwareIntelligenceOrchestrator:

    def __init__(self):

        self.registry = SelfAwarenessRegistry()
        self.assessor = CapabilityAssessmentEngine()
        self.monitor = SelfStateMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseSelfAwareIntelligence",
            "self_aware"
        )

        assessment = self.assessor.assess(
            "EnterpriseReasoningCapability",
            [
                "Accuracy",
                "Performance",
                "Adaptability"
            ]
        )

        state = self.monitor.update(
            "EnterpriseSelfAwareIntelligence",
            "active"
        )

        return {
            "status": "self_aware_intelligence_ready",
            "registry": registered,
            "assessment": assessment,
            "state": state
        }

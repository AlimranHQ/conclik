from app.core.cognitive_intelligence.registry.cognitive_registry import CognitiveRegistry
from app.core.cognitive_intelligence.reasoning.reasoning_engine import ReasoningEngine
from app.core.cognitive_intelligence.monitoring.cognitive_state_monitor import CognitiveStateMonitor


class CognitiveIntelligenceOrchestrator:

    def __init__(self):

        self.registry = CognitiveRegistry()
        self.reasoner = ReasoningEngine()
        self.monitor = CognitiveStateMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseCognitiveIntelligence",
            "cognitive"
        )

        reasoning = self.reasoner.reason(
            "Enterprise AI Context",
            "Improve Autonomous Reasoning"
        )

        state = self.monitor.update(
            "EnterpriseCognitiveIntelligence",
            "active"
        )

        return {
            "status": "cognitive_intelligence_ready",
            "registry": registered,
            "reasoning": reasoning,
            "state": state
        }

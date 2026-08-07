from app.core.general_intelligence.registry.general_intelligence_registry import GeneralIntelligenceRegistry
from app.core.general_intelligence.fusion.intelligence_fusion_engine import IntelligenceFusionEngine
from app.core.general_intelligence.monitoring.general_intelligence_state_monitor import GeneralIntelligenceStateMonitor


class GeneralIntelligenceOrchestrator:

    def __init__(self):
        self.registry = GeneralIntelligenceRegistry()
        self.fusion = IntelligenceFusionEngine()
        self.monitor = GeneralIntelligenceStateMonitor()

    def run(self):

        registry = self.registry.register(
            "EnterpriseAGICore",
            "general_intelligence"
        )

        fusion = self.fusion.fuse(
            "EnterpriseAGICore",
            [
                "Cognitive Intelligence",
                "Conscious Intelligence",
                "Self-Aware Intelligence",
                "Reflective Intelligence",
                "Evolutionary Intelligence",
                "Emergent Intelligence",
                "Unified Intelligence",
                "Autonomous Unified Intelligence",
                "Self-Directed Intelligence",
                "Self-Evolving Intelligence",
                "Recursive Intelligence"
            ]
        )

        state = self.monitor.update(
            "EnterpriseAGICore",
            "active"
        )

        return {
            "status": "general_intelligence_ready",
            "registry": registry,
            "fusion": fusion,
            "state": state
        }

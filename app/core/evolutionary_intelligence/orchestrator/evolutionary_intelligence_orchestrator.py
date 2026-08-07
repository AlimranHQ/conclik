from app.core.evolutionary_intelligence.registry.evolution_registry import EvolutionRegistry
from app.core.evolutionary_intelligence.analysis.evolution_analysis_engine import EvolutionAnalysisEngine
from app.core.evolutionary_intelligence.monitoring.evolution_state_monitor import EvolutionStateMonitor


class EvolutionaryIntelligenceOrchestrator:

    def __init__(self):

        self.registry = EvolutionRegistry()
        self.analyzer = EvolutionAnalysisEngine()
        self.monitor = EvolutionStateMonitor()


    def run(self):

        registered = self.registry.register(
            "IntelligenceEvolution",
            "ai_evolution"
        )

        analysis = self.analyzer.analyze(
            "IntelligenceEvolution",
            [
                "Performance",
                "Adaptability",
                "Growth"
            ]
        )

        state = self.monitor.update(
            "IntelligenceEvolution",
            "completed"
        )

        return {
            "status": "evolutionary_intelligence_ready",
            "registry": registered,
            "analysis": analysis,
            "state": state
        }

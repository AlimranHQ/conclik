from app.core.adaptive_intelligence.registry.adaptation_registry import AdaptationRegistry
from app.core.adaptive_intelligence.evaluation.strategy_evaluation_engine import StrategyEvaluationEngine
from app.core.adaptive_intelligence.monitoring.adaptation_state_monitor import AdaptationStateMonitor


class AdaptiveIntelligenceOrchestrator:

    def __init__(self):

        self.registry = AdaptationRegistry()
        self.evaluation = StrategyEvaluationEngine()
        self.monitor = AdaptationStateMonitor()


    def run(self):

        registered = self.registry.register(
            "LearningOptimizationAdaptation",
            "ai_adaptation"
        )

        evaluation = self.evaluation.evaluate(
            "LearningOptimizationStrategy",
            [
                "Accuracy",
                "Efficiency",
                "Improvement"
            ]
        )

        state = self.monitor.update(
            "LearningOptimizationStrategy",
            "optimized"
        )

        return {
            "status": "adaptive_intelligence_ready",
            "registry": registered,
            "evaluation": evaluation,
            "state": state
        }

from app.core.self_directed_intelligence.registry.goal_direction_registry import GoalDirectionRegistry
from app.core.self_directed_intelligence.adaptation.strategy_adaptation_engine import StrategyAdaptationEngine
from app.core.self_directed_intelligence.monitoring.self_improvement_monitor import SelfImprovementMonitor


class SelfDirectedIntelligenceOrchestrator:

    def __init__(self):

        self.registry = GoalDirectionRegistry()
        self.adapter = StrategyAdaptationEngine()
        self.monitor = SelfImprovementMonitor()


    def run(self):

        goal = self.registry.register(
            "EnterpriseSelfDirectedIntelligence",
            "self_directed_goal"
        )

        adaptation = self.adapter.adapt(
            "ContinuousImprovementStrategy",
            [
                "Performance",
                "Accuracy",
                "Adaptability"
            ]
        )

        improvement = self.monitor.update(
            "EnterpriseSelfDirectedIntelligence",
            "optimized"
        )

        return {
            "status": "self_directed_intelligence_ready",
            "goal": goal,
            "adaptation": adaptation,
            "improvement": improvement
        }

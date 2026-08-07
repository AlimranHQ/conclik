from app.core.autonomous_intelligence.registry.autonomy_registry import AutonomyRegistry
from app.core.autonomous_intelligence.planning.action_planning_engine import ActionPlanningEngine
from app.core.autonomous_intelligence.monitoring.autonomy_state_monitor import AutonomyStateMonitor


class AutonomousIntelligenceOrchestrator:

    def __init__(self):

        self.registry = AutonomyRegistry()
        self.planner = ActionPlanningEngine()
        self.monitor = AutonomyStateMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseDecisionAutonomy",
            "ai_autonomy"
        )

        plan = self.planner.create_plan(
            "EnterpriseDecisionAutonomy",
            [
                "Analyze Context",
                "Select Action",
                "Execute Decision"
            ]
        )

        state = self.monitor.update(
            "EnterpriseDecisionAutonomy",
            "completed"
        )

        return {
            "status": "autonomous_intelligence_ready",
            "registry": registered,
            "plan": plan,
            "state": state
        }

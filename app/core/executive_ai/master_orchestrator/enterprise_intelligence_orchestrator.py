from app.core.executive_ai.dashboard.enterprise_intelligence_dashboard import EnterpriseIntelligenceDashboard
from app.core.executive_ai.reporting.enterprise_intelligence_reporter import EnterpriseIntelligenceReporter
from app.core.executive_ai.decision.enterprise_decision_engine import EnterpriseDecisionEngine
from app.core.executive_ai.recommendation.enterprise_recommendation_engine import EnterpriseRecommendationEngine
from app.core.executive_ai.action_plan.enterprise_action_planner import EnterpriseActionPlanner
from app.core.executive_ai.execution_tracking.execution_tracking_engine import EnterpriseExecutionTrackingEngine
from app.core.executive_ai.outcome_monitoring.outcome_monitoring_engine import EnterpriseOutcomeMonitoringEngine
from app.core.executive_ai.continuous_improvement.continuous_improvement_engine import EnterpriseContinuousImprovementEngine


class EnterpriseIntelligenceOrchestrator:

    def run(self):

        dashboard = EnterpriseIntelligenceDashboard().generate()

        report = EnterpriseIntelligenceReporter().generate()

        decision = EnterpriseDecisionEngine().decide()

        recommendation = EnterpriseRecommendationEngine().recommend()

        action_plan = EnterpriseActionPlanner().create_plan()

        execution = EnterpriseExecutionTrackingEngine().track()

        outcome = EnterpriseOutcomeMonitoringEngine().monitor()

        improvement = EnterpriseContinuousImprovementEngine().analyze()


        return {

            "status": "enterprise_intelligence_complete",

            "dashboard": dashboard,

            "report": report,

            "decision": decision,

            "recommendation": recommendation,

            "action_plan": action_plan,

            "execution": execution,

            "outcome": outcome,

            "improvement": improvement,

            "score": outcome["success_score"]

        }

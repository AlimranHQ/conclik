from app.core.workflow_intelligence.registry.workflow_registry import WorkflowRegistry
from app.core.workflow_intelligence.planner.workflow_planner_engine import WorkflowPlannerEngine
from app.core.workflow_intelligence.monitoring.workflow_execution_monitor import WorkflowExecutionMonitor


class WorkflowIntelligenceOrchestrator:

    def __init__(self):

        self.registry = WorkflowRegistry()
        self.planner = WorkflowPlannerEngine()
        self.monitor = WorkflowExecutionMonitor()


    def run(self):

        registered = self.registry.register(
            "EnterpriseReportWorkflow",
            "intelligent_workflow"
        )

        plan = self.planner.create_plan(
            "EnterpriseReportWorkflow",
            [
                "Collect Data",
                "Analyze Report",
                "Generate Insight"
            ]
        )

        execution = self.monitor.update(
            "EnterpriseReportWorkflow",
            "completed"
        )

        return {
            "status": "workflow_intelligence_ready",
            "registry": registered,
            "plan": plan,
            "execution": execution
        }

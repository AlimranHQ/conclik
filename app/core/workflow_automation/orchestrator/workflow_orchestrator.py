from app.core.workflow_automation.definition.workflow_definition_engine import WorkflowDefinitionEngine
from app.core.workflow_automation.trigger.workflow_trigger_engine import WorkflowTriggerEngine
from app.core.workflow_automation.executor.workflow_executor import WorkflowExecutor
from app.core.workflow_automation.scheduler.scheduled_workflow_engine import ScheduledWorkflowEngine
from app.core.workflow_automation.event.event_automation_engine import EventAutomationEngine


class WorkflowOrchestrator:

    def __init__(self):
        self.definition = WorkflowDefinitionEngine()
        self.trigger = WorkflowTriggerEngine()
        self.executor = WorkflowExecutor()
        self.scheduler = ScheduledWorkflowEngine()
        self.event = EventAutomationEngine()

    def run(self):

        workflow = self.definition.create(
            "Enterprise Morning Workflow",
            "08:00",
            [
                "check_email",
                "analyze_pdf",
                "update_knowledge"
            ]
        )["workflow"]

        trigger = self.trigger.evaluate(
            workflow["trigger"],
            "08:00"
        )

        if not trigger["activated"]:
            return {
                "status": "workflow_not_triggered"
            }

        schedule = self.scheduler.schedule(
            workflow["name"],
            workflow["trigger"]
        )

        event = self.event.process(
            "email_received",
            workflow["name"]
        )

        execution = self.executor.execute(workflow)

        return {
            "status": "workflow_ready",
            "workflow": workflow["name"],
            "schedule": schedule,
            "event": event,
            "execution": execution
        }

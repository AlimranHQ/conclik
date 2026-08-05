from app.core.executive_ai.workflow.enterprise_workflow_engine import EnterpriseWorkflowEngine
from app.core.executive_ai.master_orchestrator.enterprise_intelligence_orchestrator import EnterpriseIntelligenceOrchestrator


class EnterpriseIntelligenceRuntime:

    def run(self):

        workflow = EnterpriseWorkflowEngine().execute()

        intelligence = EnterpriseIntelligenceOrchestrator().run()

        return {
            "status": "runtime_ready",
            "workflow": workflow["status"],
            "enterprise_status": intelligence["status"],
            "score": intelligence["score"]
        }

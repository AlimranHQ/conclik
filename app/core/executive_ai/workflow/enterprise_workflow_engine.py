from app.core.executive_ai.session_manager.enterprise_session_manager import EnterpriseSessionManager
from app.core.executive_ai.policy_enforcement.policy_enforcement_engine import EnterprisePolicyEnforcementEngine


class EnterpriseWorkflowEngine:

    def execute(self):

        session = EnterpriseSessionManager().create_session()

        policy = EnterprisePolicyEnforcementEngine().enforce({
            "service": "decision",
            "user": session["session"]["user"]
        })

        return {
            "status": "workflow_ready",
            "session": session["status"],
            "policy": policy["status"],
            "authorized": policy["allowed"]
        }

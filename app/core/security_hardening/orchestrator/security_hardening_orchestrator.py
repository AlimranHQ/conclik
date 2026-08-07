from app.core.security_hardening.access.access_control_manager import AccessControlManager
from app.core.security_hardening.policy.security_policy_engine import SecurityPolicyEngine
from app.core.security_hardening.permission.permission_manager import PermissionManager


class SecurityHardeningOrchestrator:

    def __init__(self):

        self.access = AccessControlManager()
        self.policy = SecurityPolicyEngine()
        self.permission = PermissionManager()


    def secure(self):

        access = self.access.grant(
            "enterprise_admin",
            "Enterprise AI Report",
            "analyze"
        )

        policy = self.policy.create_policy(
            "admin",
            "Enterprise AI Report",
            "analyze"
        )

        permission = self.permission.assign(
            "KnowledgeAgent",
            "analyze_report"
        )

        return {
            "status": "security_hardening_ready",
            "access": access,
            "policy": policy,
            "permission": permission
        }

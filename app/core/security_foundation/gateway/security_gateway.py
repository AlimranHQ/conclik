from app.core.security_foundation.identity.identity_manager import IdentityManager
from app.core.security_foundation.policy.security_policy_engine import SecurityPolicyEngine
from app.core.security_foundation.threat_detection.threat_detector import ThreatDetector


class SecurityGateway:

    def __init__(self):
        self.identity = IdentityManager()
        self.policy = SecurityPolicyEngine()
        self.threat = ThreatDetector()


    def authorize(self, user, skill, action, request):

        identity_check = self.identity.authenticate(user)

        if not identity_check["active"]:
            return {
                "status": "blocked",
                "reason": "identity_failed"
            }


        threat_check = self.threat.analyze(request)

        if threat_check["threat_detected"]:
            return {
                "status": "blocked",
                "reason": "threat_detected"
            }


        policy_check = self.policy.check(
            skill,
            action
        )

        if not policy_check["allowed"]:
            return {
                "status": "blocked",
                "reason": "policy_denied"
            }


        return {
            "status": "security_gateway_authorized",
            "user": user,
            "skill": skill,
            "action": action,
            "authorized": True
        }

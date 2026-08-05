from app.core.capability_framework.security.capability_security_adapter import CapabilitySecurityAdapter


class SecureSkillRouter:

    def __init__(self):
        self.security = CapabilitySecurityAdapter()


    def route(self, skill, user="enterprise_admin"):

        check = self.security.validate(
            user,
            skill,
            "generate"
        )

        if not check["authorized"]:
            return {
                "status": "skill_route_blocked",
                "security": check
            }


        return {
            "status": "skill_routed_securely",
            "skill": skill,
            "security": check
        }

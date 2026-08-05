from app.core.capability_framework.security.capability_security_adapter import CapabilitySecurityAdapter


class SecureSkillLoader:

    def __init__(self):
        self.security = CapabilitySecurityAdapter()
        self.loaded = []


    def load(self, skill, user="enterprise_admin"):

        check = self.security.validate(
            user,
            skill,
            "generate"
        )

        if not check["authorized"]:
            return {
                "status": "skill_load_blocked",
                "security": check
            }


        self.loaded.append(skill)

        return {
            "status": "skill_loaded_securely",
            "skill": skill,
            "security": check
        }

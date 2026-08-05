from app.core.security_foundation.runtime.secure_runtime import SecureRuntime


class SecureSkillRuntime:

    def __init__(self):
        self.runtime = SecureRuntime()


    def execute(self, skill, request, user="enterprise_admin"):

        result = self.runtime.execute(
            skill,
            request
        )

        return {
            "status": "skill_runtime_execution_complete",
            "skill": skill,
            "request": request,
            "security": result
        }

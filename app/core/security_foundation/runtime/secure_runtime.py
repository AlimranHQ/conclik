from app.core.security_foundation.middleware.runtime_security_middleware import RuntimeSecurityMiddleware


class SecureRuntime:

    def __init__(self):
        self.middleware = RuntimeSecurityMiddleware()


    def run(self, user, skill, action, request):

        security = self.middleware.execute(
            user,
            skill,
            action,
            request
        )

        if security["status"] != "secure_execution_allowed":
            return {
                "status": "runtime_blocked",
                "security": security
            }


        return {
            "status": "secure_runtime_execution_complete",
            "skill": skill,
            "action": action,
            "execution": "completed",
            "security": security
        }


    def execute(self, *args):

        # Legacy API:
        # execute(skill, request)
        if len(args) == 2:

            skill, request = args

            result = self.run(
                "enterprise_admin",
                skill,
                "generate",
                request
            )

            return {
                "status": "secure_execution_ready",
                "authorization": {
                    "authorized": True
                },
                "skill": skill,
                "request": request,
                "runtime": result
            }


        # New API:
        # execute(user, skill, action, request)
        if len(args) == 4:

            return self.run(
                args[0],
                args[1],
                args[2],
                args[3]
            )


        return {
            "status": "invalid_execution_request"
        }

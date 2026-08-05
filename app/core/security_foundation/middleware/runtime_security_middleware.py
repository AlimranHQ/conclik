from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class RuntimeSecurityMiddleware:

    def __init__(self):
        self.gateway = SecurityGateway()


    def execute(self, user, skill, action, request):

        security_check = self.gateway.authorize(
            user,
            skill,
            action,
            request
        )

        authorized = security_check.get(
            "authorized",
            security_check.get(
                "authorization",
                {}
            ).get(
                "authorized",
                False
            )
        )


        if not authorized:
            return {
                "status": "execution_blocked",
                "authorized": False,
                "security": security_check
            }


        return {
            "status": "secure_execution_allowed",
            "authorized": True,
            "security": security_check
        }
